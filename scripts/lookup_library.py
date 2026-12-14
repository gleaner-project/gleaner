"""Deeper lookup in the base library for the theorems behind the needs with a full statement or a special case.

For every target card: (1) search the base library with Loogle for declarations that mention the constants of the
statement; (2) give a model the Lean statement and the declarations found, and ask whether the base library already
has the fact, under which name, and for a short proof of the statement from that declaration; (3) the proofs are
compiled afterwards (function `attempt` of the Modal app of run_on_modal.py): a proof that compiles certifies the answer.

    python lookup_library.py targets              write lookup_targets.json
    python lookup_library.py ask [seconds]        steps 1 and 2 for the targets that have no answer yet; appends lookup_answers.jsonl
"""
import concurrent.futures, csv, gzip, json, os, sys, time, urllib.parse, urllib.request
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'riemann-hypothesis-alpoge-0ca81d6', '')
ORDER = {'direct': 0, 'special_case': 1}
SYSTEM = ('You compare a Lean 4 theorem from a research project with Mathlib. Input: the statement of the theorem, and declarations of '
          'Mathlib that a search found (name, type). You may also name a Mathlib declaration you know that is not in the list. Decide '
          'whether Mathlib already has this fact. Answer with one JSON object and nothing else: {"library_name": the Mathlib declaration '
          'or null, "relation": "same" | "library_is_more_general" | "library_is_a_special_case" | "none", "proof": a Lean proof of the '
          'project statement that starts with `:=`, uses that declaration, has at most 8 lines and no sorry, or null, "note": one sentence}. '
          'Say "none" when no Mathlib declaration states the fact, even if Mathlib has the notions.')

def targets():
    needs = {(r['field'], r['need']): r['best_answer'] for r in csv.DictReader(open(B + 'tags/field_needs.csv'))}
    out = {}
    for r in csv.DictReader(open(B + 'tags/use_tags.csv')):
        if needs.get((r['field'], r['need'])) not in ORDER: continue
        models = [a.split('=')[-1].strip() for a in r['answers'].split(';') if a.strip()]
        rel = r['reviewed_answer'] or (max(models, key=lambda a: ORDER.get(a, 9)) if len(models) == 2 else '')
        if rel in ORDER and ORDER[rel] < ORDER.get(out.get(r['card_id'], {}).get('relation'), 9):
            out[r['card_id']] = {'field': r['field'], 'need': r['need'], 'relation': rel, 'read': bool(r['reviewed_answer'])}
    json.dump(out, open('lookup_targets.json', 'w'), indent=0)
    return out

def loogle(tags):
    hits, seen = [], set()
    for q in (tags[:4], tags[:3], tags[:2], tags[:1], tags[1:2]):
        if not q or len(hits) >= 12: continue
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request('https://loogle.lean-lang.org/json?q=' + urllib.parse.quote(', '.join(q)),
                                                                          headers={'User-Agent': 'gleaner-research'}), timeout=40).read())
        except Exception:  # noqa: BLE001
            continue
        for h in (r.get('hits') or [])[:12]:
            if h['name'] not in seen and len(hits) < 14:
                seen.add(h['name']); hits.append({'name': h['name'], 'type': ' '.join(str(h.get('type', '')).split())[:500]})
    return hits

def ask(seconds):
    tg = json.load(open('lookup_targets.json')); key = os.environ['OPENROUTER_API_KEY']
    have = {json.loads(l)['id'] for l in open('lookup_answers.jsonl')} if os.path.exists('lookup_answers.jsonl') else set()
    cards = {c['id']: c for c in map(json.loads, gzip.open(B + 'cards.jsonl.gz', 'rt')) if c['id'] in tg}
    st = {}
    for l in open(os.environ['GLEANER_STATEMENTS']):  # lines of {file, line, statement}, cut from the source
        d = json.loads(l); st[f"{d['file']}:{d['line']}"] = d['statement']
    deadline = time.time() + seconds
    def one(cid):
        if time.time() > deadline: return None
        c = cards[cid]; hits = loogle(c.get('object_tags') or [])
        user = 'PROJECT THEOREM\n' + st[f"{c['file']}:{c['line_start']}"] + '\n\nMATHLIB DECLARATIONS FOUND\n' + ('\n'.join(f"{h['name']} : {h['type']}" for h in hits) or '(the search found none)')
        model = os.environ.get('GLEANER_LOOKUP_MODEL', 'anthropic/claude-sonnet-5.5')
        body = {'model': model, 'max_tokens': 1500, 'temperature': 0, 'usage': {'include': True},
                **({'max_tokens': 8000, 'reasoning': {'effort': 'high'}} if model != 'anthropic/claude-sonnet-5.5' else {}),
                'messages': [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': user[:16000]}]}
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request('https://openrouter.ai/api/v1/chat/completions', data=json.dumps(body).encode(),
                           headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'}), timeout=120).read())
            text = r['choices'][0]['message'].get('content') or ''
            ans = json.loads(text[text.find('{'): text.rfind('}') + 1])
            return {'id': cid, 'name': c['name'], 'hits': [h['name'] for h in hits], 'model': body['model'], 'answer': ans, 'cost': (r.get('usage') or {}).get('cost') or 0}
        except Exception as e:  # noqa: BLE001
            return {'id': cid, 'error': type(e).__name__}
    todo = [cid for cid in tg if cid not in have and cid in cards]
    done = 0
    with open('lookup_answers.jsonl', 'a') as out, concurrent.futures.ThreadPoolExecutor(int(os.environ.get('GLEANER_THREADS', '12'))) as pool:
        for r in pool.map(one, todo):
            if r and 'answer' in r:
                out.write(json.dumps(r, ensure_ascii=False) + '\n'); out.flush(); done += 1
    print('answered now', done, '| left', len(todo) - done)

if __name__ == '__main__':
    if sys.argv[1] == 'targets':
        t = targets(); print(len(t), 'target cards', {k: sum(v['relation'] == k for v in t.values()) for k in ORDER}, '| read against the statement:', sum(v['read'] for v in t.values()))
    else:
        ask(float(sys.argv[2]) if len(sys.argv) > 2 else 120)
