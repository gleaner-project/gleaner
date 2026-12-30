"""Judge again, with stronger models and against the Lean statement, the pairs of need and theorem that decide an
answer. This step calls models.

    GLEANER_STATEMENTS=statements.jsonl python scripts/referee.py ask [--seconds 110]     can be repeated
    GLEANER_STATEMENTS=statements.jsonl GLEANER_CONDITIONS=conditions.jsonl.gz \\
        python scripts/referee.py ask-counted [--seconds 110]                             can be repeated
    python scripts/referee.py apply                                                      no model

`ask` judges the pairs in doubt with one stronger model: a theorem that only one of the two small judging models
connected to the need as a full statement or a special case; and a theorem counted as a full statement or a special
case of a need whose sentence the check of the needs (check_needs.py) found imprecise or incorrect. For the second
kind the theorem is compared with the precise statement that the check proposed.

`ask-counted` then judges every pair that counts as a full statement or a special case, with two stronger models of
different vendors. They also see the conditions that the Lean file declares before the theorem (`variable` lines;
describe_with_conditions.py collects them), because a statement can depend on them: a theorem about a contraction on a
nonarchimedean field looks like one about Euclidean space when the field is declared earlier. Where the two differ, a
third model of a third vendor judges the pair, and the middle one of the three answers counts. A pair for which Lean has
compiled a proof of the need from the theorem (bridge_full_statements.py), with a formal statement judged faithful, is a
full statement.

The models see the Lean statement, which is not in the public files; GLEANER_STATEMENTS names a file with one JSON
object per line (file, line, statement), and GLEANER_CONDITIONS one with (id, conditions).

`apply` writes the answers into reviewed_answers.csv, where an answer replaces the judgement of the two small models
for that pair (the reviewer column says who gave it), and keeps the answers it replaces in referee_replaced.csv.
"""
import argparse, collections, concurrent.futures, csv, gzip, json, os, threading, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6')
MODEL, REASONING = 'anthropic/claude-opus-5.5', {'effort': 'medium'}
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
PAIR_OF_MODELS = [('anthropic/claude-opus-5.5', {'effort': 'medium'}), ('openai/gpt-6.2-sol', {'effort': 'medium'})]   # ask-counted
THIRD = ('google/gemini-4-carbon', {'effort': 'medium'})   # ask-counted, where the two differ
COUNTED = os.path.join(BASE, 'tags', 'referee_counted_answers.jsonl')
BRIDGES = os.path.join(ROOT, 'results', 'runs', 'bridge_full_statements.jsonl')
# List prices per million input and output tokens, used when a call reports no cost.
PRICES = {'openai/gpt-6.2-sol': (2.0, 10.0), 'anthropic/claude-opus-5.5': (4.0, 20.0)}
ORDER = {'direct': 0, 'special_case': 1, 'tool': 2, 'background': 3, 'unrelated': 4}
SYSTEM = '''You compare a theorem from a formal proof with a mathematical fact that an applied field relies on (a need). You see the need, the Lean 4 statement of the theorem, and a description of the theorem that a model wrote. Judge from the Lean statement; the description can be wrong.

Answer with one JSON object: {"relation": "direct" or "special_case" or "tool" or "unrelated", "reason": "<at most 40 words: what the theorem states and how that differs from the need>"}

direct: the theorem states the need in full, possibly in an equivalent or a more general form. Someone who needs the fact can cite this theorem for it.
special_case: the theorem states the need under extra restrictions, or states only a part of it.
tool: the theorem does not state the need even in a special case, but it is a lemma that a proof of the need would plausibly use.
unrelated: a different subject. Shared words, symbols or objects (a function called v, a matrix, a measure) do not make a relation.

Be strict about direct: every object and hypothesis of the need must be matched.'''


SYSTEM_CONDITIONS = SYSTEM.replace('You see the need, the Lean 4 statement of the theorem, and a description of the theorem that a model wrote.',
                                   'You see the need, the conditions that the Lean file declares before the theorem (they are part of the theorem), '
                                   'the Lean 4 statement of the theorem, and a description of the theorem that a model wrote.')


def pairs():
    csv.field_size_limit(10 ** 9)
    checks = {}
    for path in os.listdir(os.path.join(BASE, 'fields', 'checks')):
        if path.endswith('.csv'):
            for r in csv.DictReader(open(os.path.join(BASE, 'fields', 'checks', path))):
                if r['flagged_by'] == 'both models' and r['claude-opus-5.5: precise_statement']:
                    checks[(path[:-4], r['need'])] = r['claude-opus-5.5: precise_statement']
    needs = {(r['field'], r['need']): r['text'] for r in csv.DictReader(open(os.path.join(BASE, 'tags', 'field_needs.csv')))}
    reviewed = {(r['field'], r['need'], r['card_id']): r for r in csv.DictReader(open(os.path.join(BASE, 'reviewed_answers.csv')))}
    out = []
    for line in gzip.open(os.path.join(BASE, 'cards.jsonl.gz'), 'rt'):
        c = json.loads(line)
        for u in c.get('use') or []:
            key = (u['field'], u['need'])
            answers = [a for a in u['sources'].values() if a in ORDER]
            rev = reviewed.get((u['field'], u['need'], c['id']))
            if rev and rev['reviewer'].startswith(MODEL):
                continue
            strong = (rev['reviewed_answer'] in ('direct', 'special_case')) if rev else \
                (u['level'] == 1 and max(ORDER[a] for a in answers) <= 1)
            disputed = not rev and u['level'] == 2 and min(ORDER[a] for a in answers) <= 1
            if (strong and key in checks) or disputed:
                out.append({'field': u['field'], 'need': u['need'], 'card': c['id'], 'name': c['name'], 'file': c['file'], 'line': c['line_start'],
                            'gloss': c.get('gloss', ''), 'need_text': checks.get(key) or needs[key], 'precise': key in checks,
                            'kind': 'need restated' if strong else 'one model only', 'before': rev['reviewed_answer'] if rev else '; '.join(f'{m}={a}' for m, a in sorted(u['sources'].items()))})
    return out


def run(seconds):
    st = {}
    for line in open(os.environ['GLEANER_STATEMENTS']):
        s = json.loads(line); st[(s['file'], s['line'])] = s['statement']
    path = os.path.join(BASE, 'tags', 'referee_answers.jsonl')
    done = {(r['field'], r['need'], r['card']) for r in map(json.loads, open(path))} if os.path.exists(path) else set()
    todo = [p for p in pairs() if (p['field'], p['need'], p['card']) not in done]
    lock, start, cost, k = threading.Lock(), time.time(), [0.0], [0]

    def work(p):
        if time.time() - start > seconds:
            return
        user = f"NEED\n{p['need_text']}\n\nTHEOREM (Lean 4)\n{st.get((p['file'], p['line']), '')[:6000]}\n\nDESCRIPTION OF THE THEOREM (written by a model)\n{p['gloss']}"
        body = {'model': MODEL, 'max_tokens': 3000, 'usage': {'include': True}, 'reasoning': REASONING,
                'messages': [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': user}]}
        for attempt in range(2):
            try:
                req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                    'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
                r = json.loads(urllib.request.urlopen(req, timeout=120).read())
                text = (r['choices'][0]['message'].get('content') or '').strip()
                out = json.loads(text[text.find('{'): text.rfind('}') + 1])
                if out.get('relation') not in ORDER:
                    return
                with lock:
                    cost[0] += (r.get('usage') or {}).get('cost') or 0; k[0] += 1
                    with open(path, 'a') as fh:
                        fh.write(json.dumps({**{x: p[x] for x in ('field', 'need', 'card', 'name', 'kind', 'precise', 'before')},
                                             'relation': out['relation'], 'reason': str(out.get('reason', ''))[:400],
                                             'cost_usd': (r.get('usage') or {}).get('cost') or 0}, ensure_ascii=False) + '\n')
                return
            except urllib.error.HTTPError as e:
                if e.code in (401, 402, 403):
                    raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
                time.sleep(3)
            except Exception:  # noqa: BLE001
                time.sleep(1)
    with concurrent.futures.ThreadPoolExecutor(20) as pool:
        list(pool.map(work, todo))
    print('asked', k[0], 'of', len(todo), 'left; cost', round(cost[0], 3))


def counted_pairs():
    """Every pair that counts as a full statement or a special case after `ask` has been applied."""
    csv.field_size_limit(10 ** 9)
    precise = {}
    for path in os.listdir(os.path.join(BASE, 'fields', 'checks')):
        if path.endswith('.csv'):
            for r in csv.DictReader(open(os.path.join(BASE, 'fields', 'checks', path))):
                if r['flagged_by'] == 'both models' and r['claude-opus-5.5: precise_statement']:
                    precise[(path[:-4], r['need'])] = r['claude-opus-5.5: precise_statement']
    needs = {(r['field'], r['need']): r['text'] for r in csv.DictReader(open(os.path.join(BASE, 'tags', 'field_needs.csv')))}
    reviewed = {(r['field'], r['need'], r['card_id']): r for r in csv.DictReader(open(os.path.join(BASE, 'reviewed_answers.csv')))}
    out = []
    for line in gzip.open(os.path.join(BASE, 'cards.jsonl.gz'), 'rt'):
        c = json.loads(line)
        for u in c.get('use') or []:
            key, rev = (u['field'], u['need']), reviewed.get((u['field'], u['need'], c['id']))
            answers = [a for a in u['sources'].values() if a in ORDER]
            now = rev['reviewed_answer'] if rev else (max(answers, key=ORDER.get) if u['level'] == 1 else 'tool')
            if now in ('direct', 'special_case') and not (rev and ' and ' in rev['reviewer']):
                out.append({'field': key[0], 'need': key[1], 'card': c['id'], 'name': c['name'], 'gloss': c.get('gloss', ''),
                            'need_text': precise.get(key) or needs[key], 'precise': key in precise, 'before': now,
                            'before_by': rev['reviewer'] if rev else 'the two small judging models'})
    return out


def answers_by_pair():
    out = collections.defaultdict(dict)
    for r in map(json.loads, open(COUNTED)):
        out[(r['field'], r['need'], r['card'])][r['model']] = r
    return out


def differ(answers):
    """True when the two models disagree on whether the pair counts, or on whether it is a full statement."""
    ranks = {min(ORDER[answers[m]['relation']], 2) for m, _ in PAIR_OF_MODELS}
    return len(ranks) > 1


def run_counted(seconds):
    st = {}
    for line in open(os.environ['GLEANER_STATEMENTS']):
        s = json.loads(line); st[f"rh-alpoge-0ca81d6:{s['file']}:{s['line']}"] = s['statement']
    conditions = {r['id']: r['conditions'] for r in map(json.loads, gzip.open(os.environ['GLEANER_CONDITIONS'], 'rt'))}
    done = {(r['field'], r['need'], r['card'], r['model']) for r in map(json.loads, open(COUNTED))} if os.path.exists(COUNTED) else set()
    todo = [(p, m, e) for p in counted_pairs() for m, e in PAIR_OF_MODELS if (p['field'], p['need'], p['card'], m) not in done]
    if not todo:   # the two models have judged every pair: ask the third where they differ
        given = answers_by_pair()
        todo = [(p, *THIRD) for p in counted_pairs() if differ(given[(p['field'], p['need'], p['card'])])
                and (p['field'], p['need'], p['card'], THIRD[0]) not in done]
    lock, start, cost, k = threading.Lock(), time.time(), [0.0], [0]

    def work(job):
        p, model, effort = job
        if time.time() - start > seconds:
            return
        user = (f"NEED\n{p['need_text']}\n\nCONDITIONS DECLARED BEFORE THE THEOREM\n{conditions.get(p['card']) or 'none'}\n\n"
                f"THEOREM (Lean 4)\n{st[p['card']]}\n\nDESCRIPTION OF THE THEOREM (written by a model)\n{p['gloss']}")
        body = {'model': model, 'max_tokens': 4000, 'usage': {'include': True}, 'reasoning': effort,
                'messages': [{'role': 'system', 'content': SYSTEM_CONDITIONS}, {'role': 'user', 'content': user}]}
        for attempt in range(3):
            try:
                req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                    'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
                r = json.loads(urllib.request.urlopen(req, timeout=120).read())
                text = r['choices'][0]['message'].get('content') or ''
                out = json.loads(text[text.find('{'): text.rfind('}') + 1])
                if out.get('relation') not in ORDER:
                    continue
                u = r['usage']
                usd = u.get('cost') or (u['prompt_tokens'] * PRICES[model][0] + u['completion_tokens'] * PRICES[model][1]) / 1e6
                with lock:
                    cost[0] += usd; k[0] += 1
                    with open(COUNTED, 'a') as fh:
                        fh.write(json.dumps({**{x: p[x] for x in ('field', 'need', 'card', 'name', 'before', 'before_by', 'precise')}, 'relation': out['relation'],
                                             'reason': str(out.get('reason', ''))[:400], 'model': model, 'cost_usd': usd}, ensure_ascii=False) + '\n')
                return
            except urllib.error.HTTPError as e:
                if e.code in (401, 402, 403):
                    raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
                time.sleep(3)
            except Exception:  # noqa: BLE001
                time.sleep(1)
    with concurrent.futures.ThreadPoolExecutor(20) as pool:
        list(pool.map(work, todo))
    print('asked', k[0], 'of', len(todo), 'left; cost', round(cost[0], 3))


def apply_counted(date):
    """Write the answer on which the stronger models settle; a compiled bridge makes a full statement."""
    path = os.path.join(BASE, 'reviewed_answers.csv')
    old = list(csv.DictReader(open(path)))
    bridged = {(r['field'], r['need'], r['card']) for r in map(json.loads, open(BRIDGES))
               if r['compiles'] and not r['card_unused'] and (r.get('judgement') or {}).get('verdict') == 'faithful'}
    new = []
    for key, a in answers_by_pair().items():
        asked = [m for m, _ in PAIR_OF_MODELS]
        if not set(asked) <= set(a):
            continue
        if differ(a):
            if THIRD[0] not in a:
                continue
            asked.append(THIRD[0])
        ranked = sorted((a[m] for m in asked), key=lambda r: ORDER[r['relation']])
        chosen = ranked[1]   # of three the middle answer, of two that agree the weaker one
        precise = ' and the precise statement of the need' if chosen['precise'] else ''
        note, relation = chosen['reason'], chosen['relation']
        if key in bridged and relation != 'direct':
            note, relation = 'Lean compiled a proof of the need from this theorem (results/runs/bridge_full_statements.jsonl).', 'direct'
        new.append({'field': key[0], 'need': key[1], 'card_id': key[2], 'name': chosen['name'], 'reviewed_answer': relation, 'note': note,
                    'reviewer': ' and '.join(asked) + ', against the Lean statement with its conditions' + precise, 'date': date})
    keys = {(r['field'], r['need'], r['card_id']) for r in new}
    before = [r for r in old if (r['field'], r['need'], r['card_id']) in keys and ' and openai/' not in r['reviewer']]
    if before:
        kept = os.path.join(BASE, 'tags', 'referee_replaced.csv')
        have = list(csv.DictReader(open(kept))) if os.path.exists(kept) else []
        with open(kept, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(old[0])); w.writeheader(); w.writerows(have + before)
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(old[0])); w.writeheader()
        w.writerows([r for r in old if (r['field'], r['need'], r['card_id']) not in keys] + new)
    print('pairs judged by the stronger models', len(new), dict(collections.Counter(r['reviewed_answer'] for r in new)))


def apply():
    rows = [json.loads(l) for l in open(os.path.join(BASE, 'tags', 'referee_answers.jsonl'))]
    path = os.path.join(BASE, 'reviewed_answers.csv')
    old = list(csv.DictReader(open(path)))
    keys = {(r['field'], r['need'], r['card']) for r in rows}
    replaced = [r for r in old if (r['field'], r['need'], r['card_id']) in keys and not r['reviewer'].startswith(MODEL)]
    if replaced:
        with open(os.path.join(BASE, 'tags', 'referee_replaced.csv'), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(old[0])); w.writeheader(); w.writerows(replaced)
    keep = [r for r in old if (r['field'], r['need'], r['card_id']) not in keys]
    new = [{'field': r['field'], 'need': r['need'], 'card_id': r['card'], 'name': r['name'], 'reviewed_answer': r['relation'],
            'note': r['reason'], 'reviewer': MODEL + (', against the Lean statement and the precise statement of the need' if r['precise'] else ', against the Lean statement'),
            'date': '2026-12-10'} for r in rows]
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(old[0])); w.writeheader(); w.writerows(keep + new)
    c = collections.Counter((r['kind'], r['relation']) for r in rows)
    print('answers', len(rows), '| replaced earlier readings', len(replaced), '| cost', round(sum(r['cost_usd'] for r in rows), 2))
    for k, v in sorted(c.items()):
        print('  ', k, v)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('command', choices=['ask', 'ask-counted', 'apply', 'count'])
    ap.add_argument('--seconds', type=int, default=110); ap.add_argument('--date', default=time.strftime('%Y-%m-%d'), help='date written with the answers of ask-counted')
    a = ap.parse_args()
    if a.command == 'ask':
        run(a.seconds)
    elif a.command == 'ask-counted':
        run_counted(a.seconds)
    elif a.command == 'apply':
        if os.path.exists(COUNTED):
            apply_counted(a.date)
        else:
            apply()
    else:
        print(collections.Counter(p['kind'] for p in pairs()))
