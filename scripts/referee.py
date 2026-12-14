"""Judge again, with a stronger model and against the Lean statement, the pairs of need and theorem where the
first judgement is least reliable. This step calls a model.

    GLEANER_STATEMENTS=statements.jsonl python scripts/referee.py ask [--seconds 110]     can be repeated
    python scripts/referee.py apply                                                      no model

Two kinds of pair are judged again: a theorem that only one of the two small judging models connected to the need
as a full statement or a special case; and a theorem counted as a full statement or a special case of a need whose
sentence the check of the needs (check_needs.py) found imprecise or incorrect. For the second kind the theorem is
compared with the precise statement that the check proposed. The model sees the Lean statement, which is not in
the public files; GLEANER_STATEMENTS names a file with one JSON object per line (file, line, statement).

`apply` writes the answers into reviewed_answers.csv, where an answer replaces the judgement of the two models
for that pair (the reviewer column says who gave it), and keeps the answers it replaces in referee_replaced.csv.
"""
import argparse, collections, concurrent.futures, csv, gzip, json, os, threading, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6')
MODEL, REASONING = 'anthropic/claude-opus-5.5', {'effort': 'medium'}
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
ORDER = {'direct': 0, 'special_case': 1, 'tool': 2, 'background': 3, 'unrelated': 4}
SYSTEM = '''You compare a theorem from a formal proof with a mathematical fact that an applied field relies on (a need). You see the need, the Lean 4 statement of the theorem, and a description of the theorem that a model wrote. Judge from the Lean statement; the description can be wrong.

Answer with one JSON object: {"relation": "direct" or "special_case" or "tool" or "unrelated", "reason": "<at most 40 words: what the theorem states and how that differs from the need>"}

direct: the theorem states the need in full, possibly in an equivalent or a more general form. Someone who needs the fact can cite this theorem for it.
special_case: the theorem states the need under extra restrictions, or states only a part of it.
tool: the theorem does not state the need even in a special case, but it is a lemma that a proof of the need would plausibly use.
unrelated: a different subject. Shared words, symbols or objects (a function called v, a matrix, a measure) do not make a relation.

Be strict about direct: every object and hypothesis of the need must be matched.'''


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
    ap = argparse.ArgumentParser(); ap.add_argument('command', choices=['ask', 'apply', 'count']); ap.add_argument('--seconds', type=int, default=110)
    a = ap.parse_args()
    if a.command == 'ask':
        run(a.seconds)
    elif a.command == 'apply':
        apply()
    else:
        print(collections.Counter(p['kind'] for p in pairs()))
