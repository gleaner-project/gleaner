"""Check the mathematics of the needs of a field profile with strong models. This step calls models.

    python scripts/check_needs.py ask control cryptography [--seconds 150]     can be repeated
    python scripts/check_needs.py tables                                       no model

A need is a fact that a field relies on, written in one sentence when the profile was drafted. Drafting and
the first review used small models and asked whether the need belongs to the field; they did not ask whether
the sentence is a correct and complete theorem, and a person of the field found needs with a missing
hypothesis and one that is false as written. This step asks that question: for each need, is it correct and
complete exactly as written, and if not, what is missing, a counterexample, and a precise statement.
Two models of different vendors answer independently.

Writes fields/checks/<field>.jsonl (one line per need and model) and fields/checks/<field>.csv.
"""
import argparse, collections, concurrent.futures, csv, json, os, threading, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6', 'fields')
MODELS = [('anthropic/claude-opus-5.5', {'effort': 'medium'}), ('openai/gpt-6.2-sol', {'effort': 'high'})]
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
SYSTEM = '''You check mathematical statements written for a catalogue of the facts that an applied field relies on. Each statement is meant to be a correct, self-contained statement of a known theorem.

Decide whether the statement you are given is correct and complete exactly as written. Look for: a hypothesis that the theorem needs and the statement omits (try to build a counterexample to the statement as written); a symbol or term that is used and not defined; a conclusion stronger than the theorem gives; a statement too vague to be a theorem; two different facts in one statement. Do not object to style, to notation, or to conventions that are standard in the field.

Answer with one JSON object:
{"verdict": "correct" or "imprecise" or "incorrect", "problem": "<empty if correct; otherwise one or two sentences>", "counterexample": "<if incorrect: a concrete counterexample to the statement as written; otherwise empty>", "precise_statement": "<if not correct: the statement with every hypothesis it needs, in one to three sentences; otherwise empty>"}

incorrect: false as written, and you can give a counterexample.
imprecise: true in spirit, but with an undefined symbol, a missing assumption that a careful textbook states, or too vague to be checked.'''
RANK = {'correct': 0, 'imprecise': 1, 'incorrect': 2}


def ask(model, reasoning, user):
    body = {'model': model, 'max_tokens': 6000, 'usage': {'include': True}, 'reasoning': reasoning,
            'messages': [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': user}]}
    for attempt in range(3):
        try:
            req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=150).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            return json.loads(text[text.find('{'): text.rfind('}') + 1]), (r.get('usage') or {}).get('cost') or 0
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            time.sleep(2 + 2 * attempt)
        except Exception:  # noqa: BLE001
            time.sleep(1)
    return None, 0


def run(fields, seconds):
    os.makedirs(os.path.join(FIELDS, 'checks'), exist_ok=True)
    todo = []
    for f in fields:
        p = json.load(open(os.path.join(FIELDS, f + '_profile.json')))
        path = os.path.join(FIELDS, 'checks', f + '.jsonl')
        done = {(r['need'], r['model']) for r in map(json.loads, open(path))} if os.path.exists(path) else set()
        todo += [(f, p['name'], n, m, rs, path) for n in p['needs'] for m, rs in MODELS if (n['id'], m) not in done]
    lock, start, cost, k = threading.Lock(), time.time(), [0.0], [0]

    def work(item):
        f, name, n, model, reasoning, path = item
        if time.time() - start > seconds:
            return
        out, c = ask(model, reasoning, f"Field: {name}\nSource named when the statement was drafted: {n.get('source') or 'none'}\nStatement: {n['need']}")
        if out is None or out.get('verdict') not in RANK:
            return
        with lock:
            cost[0] += c; k[0] += 1
            with open(path, 'a') as fh:
                fh.write(json.dumps({'need': n['id'], 'model': model, 'verdict': out['verdict'], 'problem': str(out.get('problem', '')),
                                     'counterexample': str(out.get('counterexample', '')), 'precise_statement': str(out.get('precise_statement', '')),
                                     'cost_usd': c}, ensure_ascii=False) + '\n')
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        list(pool.map(work, todo))
    print('asked', k[0], 'of', len(todo), 'left; cost', round(cost[0], 3))


def tables():
    total = collections.Counter(); cost = 0.0
    for path in sorted(p for p in os.listdir(os.path.join(FIELDS, 'checks')) if p.endswith('.jsonl')):
        f = path[:-6]
        prof = json.load(open(os.path.join(FIELDS, f + '_profile.json')))
        ans = collections.defaultdict(dict)
        for r in map(json.loads, open(os.path.join(FIELDS, 'checks', path))):
            ans[r['need']][r['model']] = r; cost += r.get('cost_usd') or 0
        rows = []
        for n in prof['needs']:
            a = ans.get(n['id'], {})
            if len(a) < len(MODELS):
                continue
            worst = max((x['verdict'] for x in a.values()), key=RANK.get)
            both = min((x['verdict'] for x in a.values()), key=RANK.get)
            rows.append({'need': n['id'], 'area': n.get('area', ''), 'statement': n['need'], 'source': n.get('source', ''),
                         'flagged_by': 'both models' if RANK[both] else ('one model' if RANK[worst] else 'none'), 'strongest_verdict': worst,
                         **{m.split('/')[-1] + ': ' + k: a[m][k] for m, _ in MODELS for k in ('verdict', 'problem', 'counterexample', 'precise_statement')}})
            total[rows[-1]['flagged_by']] += 1
        if rows:
            with open(os.path.join(FIELDS, 'checks', f + '.csv'), 'w', newline='') as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]), escapechar='\\'); w.writeheader()
                w.writerows({k: (v.replace('\x00', '') if isinstance(v, str) else v) for k, v in r.items()} for r in rows)
            c = collections.Counter(r['flagged_by'] for r in rows)
            print(f, len(rows), 'needs;', dict(c), '| flagged:', ' '.join(f"{r['need']}({r['strongest_verdict'][:3]},{r['flagged_by'][:4]})" for r in rows if r['flagged_by'] != 'none'))
    print('all:', dict(total), 'cost', round(cost, 2))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('command', choices=['ask', 'tables']); ap.add_argument('fields', nargs='*')
    ap.add_argument('--seconds', type=int, default=150)
    a = ap.parse_args()
    run(a.fields, a.seconds) if a.command == 'ask' else tables()
