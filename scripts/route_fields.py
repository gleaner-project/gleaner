"""Screen the route of the proof for the applied fields: for each published result that the proof relies on
(a named statement), which fields use the result or the theory it belongs to. This step calls models.

    python scripts/route_fields.py ask [--source published|mainline|concepts] [--seconds 150]      can be repeated
    python scripts/route_fields.py tables                   no model: writes the tables from the answers

The field pages are built from the needs of a field: facts the field relies on, looked up among the theorems
that can be stated with the base library alone. That misses what the proof does on its way: the published
results it relies on and proves again in formal form carry the concepts of the proof and have no card.
This step starts from the route. Two models of different vendors answer independently; a link counts when
both name the field, and links that only one model names are kept apart.

Sources: published (the 460 named statements of published results; judged by two small models), mainline (the 56
theorems of levels 0 to 6 of the main line) and concepts (the 100 most needed definitions of the proof that are its
own constructions and whose description passed the check); the last two are judged by two stronger models.

Reads  results/riemann-hypothesis-first-release/published/statements_described.json
Writes results/riemann-hypothesis-first-release/published/field_links_answers.jsonl   (one line per statement and model)
       results/riemann-hypothesis-first-release/published/field_links.csv, field_links_summary.json
"""
import argparse, collections, concurrent.futures, csv, json, os, threading, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, 'results', 'riemann-hypothesis-first-release', 'published')
PACKS = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6', 'fields', 'packs')
MODELS = [('anthropic/claude-haiku-5.5', {'enabled': False}), ('openai/gpt-6-luna', {'effort': 'minimal'})]
STRONG = [('anthropic/claude-opus-5.5', {'effort': 'low'}), ('openai/gpt-6.2-sol', {'effort': 'medium'})]
FIRST = os.path.dirname(PUB)
BLOB = 'https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/'
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
SYSTEM = '''You are given one published mathematical result that a very large formal proof in number theory relies on: a title and a description, both written by a model from the formal statement. You are also given a list of applied fields. Say which of these fields use this result, or work with the theory it belongs to, as a person who works in that field would judge.

Answer with one JSON object: {"fields": [{"field": "<identifier from the list>", "use": "result" or "theory", "how": "<one sentence of at most 30 words that names where in the field it is used>"}]}

"result": people in the field use this result itself, possibly in a more special form, and would recognise it by its name or its statement.
"theory": the field does not use this result, but it works with the objects the result is about (for example elliptic curves in cryptography), so the result is of interest there.

Leave a field out when the only connection is general mathematics that both use (linear algebra, measure theory, group theory, analysis). Most results of pure number theory concern no applied field; then answer {"fields": []}. Do not guess, and do not stretch.'''
ORDER = {'result': 0, 'theory': 1}


def fields():
    d = json.load(open(os.path.join(PACKS, 'index.json')))['fields']
    return {f: c['name'] for f, c in sorted(d.items())}


def ask(model, reasoning, user, system=None):
    body = {'model': model, 'max_tokens': 3000, 'usage': {'include': True}, 'reasoning': reasoning,
            'messages': [{'role': 'system', 'content': system or SYSTEM}, {'role': 'user', 'content': user}]}
    for attempt in range(3):
        try:
            req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=70).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            return json.loads(text[text.find('{'): text.rfind('}') + 1]), (r.get('usage') or {}).get('cost') or 0
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            time.sleep(2 + 2 * attempt)
        except Exception:  # noqa: BLE001  (a failed item is asked again on the next run)
            time.sleep(1)
    return None, 0


def items(source):
    """The units of one source as dicts with name, title, named_after, area, description and what the tables need."""
    if source == 'published':
        out = json.load(open(os.path.join(PUB, 'statements_described.json')))['statements']
        for s in out:
            s['what'] = 'published result that the proof relies on'
            s['status'] = {'exact': 'proved in the proof', 'conclusion': 'derived from hypotheses, not proved outright', 'other': 'stated only', 'none': 'stated only'}[s['stated_as']]
            s['in_the_proof'] = {'exact': 'a theorem of the proof has exactly this statement', 'conclusion': 'a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement',
                                 'other': 'a theorem of the proof mentions it; none states it', 'none': 'stated as a proposition; no theorem of the proof states it'}[s['stated_as']]
            s['link'] = BLOB + s['module'].replace('.', '/') + '.lean#L' + s['start_line']
        return out
    if source == 'mainline':
        out = json.load(open(os.path.join(FIRST, 'main_line_descriptions.json')))['theorems']
        for s in out:
            s.update(what='theorem on the main line of the proof', status='a theorem of the proof', theorem=s['name'], named_after='', area='main line, level ' + str(s['level']), stated_as='', used_by_main='1', used_by='0',
                     statement_carry=s.get('definitions_given', '0'), in_the_proof=f"a theorem of the proof, {s['level']} steps from the main theorem",
                     link=BLOB + s['module'].replace('.', '/') + '.lean')
        return [s for s in out if s.get('description')]
    import ast, gzip
    out = []
    for line in gzip.open(os.path.join(FIRST, 'concept_cards.jsonl.gz'), 'rt'):
        c = json.loads(line)
        check = c.get('gloss_check') or {}
        check = ast.literal_eval(check) if isinstance(check, str) and check.startswith('{') else check
        if str(c['statement_carry']) != '0' and isinstance(check, dict) and check.get('faithful') and check.get('self_contained'):
            out.append({'name': c['name'], 'title': c['name'].split('.')[-1], 'named_after': '', 'area': 'definition of the proof', 'description': c['gloss'],
                        'what': 'definition that the proof introduces', 'status': 'a definition', 'theorem': '', 'stated_as': '', 'used_by_main': str(c.get('used_by_main', '0')), 'used_by': str(c['dependents']),
                        'statement_carry': str(c['statement_carry']), 'in_the_proof': f"a definition of the proof that {int(c['dependents']):,} declarations need",
                        'link': BLOB + str(c['module']).replace('.', '/') + '.lean#L' + str(c['line_start'])})
    return sorted(out, key=lambda c: -int(c['used_by']))[:100]


def answers_path(source):
    return os.path.join(PUB, 'field_links_answers.jsonl' if source == 'published' else f'field_links_answers_{source}.jsonl')


def run(seconds, source='published'):
    st = items(source)
    models = MODELS if source == 'published' else STRONG
    system = SYSTEM if source == 'published' else SYSTEM.replace('one published mathematical result that a very large formal proof in number theory relies on',
                                                                 'one ' + st[0]['what'] + ' (a very large formal proof in number theory)').replace('this result', 'it')
    fl = fields()
    listing = '\n'.join(f'{f}: {n}' for f, n in fl.items())
    path = answers_path(source)
    done = set()
    if os.path.exists(path):
        done = {(r['name'], r['model']) for r in map(json.loads, open(path))}
    todo = [(s, m, rs) for s in st if s.get('description') for m, rs in models if (s['name'], m) not in done]
    lock, start, cost, n = threading.Lock(), time.time(), [0.0], [0]

    def work(item):
        s, model, reasoning = item
        if time.time() - start > seconds:
            return
        user = (f"{s['what'].upper()}\ntitle: {s['title']}\nnamed after: {s.get('named_after') or 'not stated'}\narea: {s['area']}\n"
                f"description: {s['description']}\n\nFIELDS\n{listing}")
        out, c = ask(model, reasoning, user, system)
        if out is None or not isinstance(out.get('fields'), list):
            return
        links = [{'field': x.get('field'), 'use': x.get('use'), 'how': str(x.get('how', ''))[:300]} for x in out['fields']
                 if isinstance(x, dict) and x.get('field') in fl and x.get('use') in ORDER]
        with lock:
            cost[0] += c; n[0] += 1
            with open(path, 'a') as fh:
                fh.write(json.dumps({'name': s['name'], 'model': model, 'fields': links, 'cost_usd': c}, ensure_ascii=False) + '\n')
    with concurrent.futures.ThreadPoolExecutor(20) as pool:
        list(pool.map(work, todo))
    print('asked', n[0], 'of', len(todo), 'left; cost', round(cost[0], 4))


def tables():
    fl = fields()
    rows, cost, asked = [], 0.0, {}
    for source in ('published', 'mainline', 'concepts'):
        if not os.path.exists(answers_path(source)):
            continue
        st = {s['name']: s for s in items(source)}
        n_models = len(MODELS if source == 'published' else STRONG)
        ans = collections.defaultdict(dict)
        for r in map(json.loads, open(answers_path(source))):
            ans[r['name']][r['model']] = {x['field']: x for x in r['fields']}
            cost += r.get('cost_usd') or 0
        asked[source] = sum(1 for a in ans.values() if len(a) == n_models)
        for name, by_model in ans.items():
            if len(by_model) < n_models or name not in st:
                continue
            s = st[name]
            for f in sorted(set().union(*by_model.values())):
                got = {m: a[f] for m, a in by_model.items() if f in a}
                both = len(got) == n_models
                use = max((x['use'] for x in got.values()), key=ORDER.get) if both else min((x['use'] for x in got.values()), key=ORDER.get)
                rows.append({'field': f, 'kind': s['what'], 'statement': name, 'title': s['title'], 'named_after': s.get('named_after', ''), 'area': s['area'],
                             'use': use, 'named_by': 'both models' if both else 'one model of two',
                             'how': ' | '.join(f"{m.split('/')[-1]}: {x['how']}" for m, x in got.items()),
                             'status': s['status'], 'in_the_proof': s['in_the_proof'], 'theorem_of_the_proof': s.get('theorem', ''), 'used_by_a_main_result': s['used_by_main'] == '1', 'declarations_that_use_it': int(s['used_by']),
                             'concepts_of_the_proof_in_its_statement': int(s['statement_carry']), 'link': s['link'], 'description': s['description']})
    rows.sort(key=lambda r: (r['field'], r['named_by'] != 'both models', ORDER[r['use']], -r['declarations_that_use_it']))
    with open(os.path.join(PUB, 'field_links.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    both = [r for r in rows if r['named_by'] == 'both models']
    per = {f: {'name': fl[f], 'both_models': {'result': sum(1 for r in both if r['field'] == f and r['use'] == 'result'),
                                               'theory': sum(1 for r in both if r['field'] == f and r['use'] == 'theory')},
               'one_model_of_two': sum(1 for r in rows if r['field'] == f and r['named_by'] != 'both models')} for f in fl}
    summary = {'units_asked': asked, 'links_named_by_both_models_by_status': dict(collections.Counter(r['status'] for r in both)), 'models': {'published': [m for m, _ in MODELS], 'mainline and concepts': [m for m, _ in STRONG]},
               'links_named_by_both_models_by_kind': dict(collections.Counter((r['kind'] + ', ' + r['use']) for r in both)),
               'statements_with_a_field_named_by_both_models': len({r['statement'] for r in both}),
               'links_named_by_both_models': len(both), 'links_named_by_one_model': len(rows) - len(both),
               'fields_with_a_link_named_by_both_models': sum(1 for p in per.values() if sum(p['both_models'].values())),
               'cost_usd': round(cost, 3), 'fields': per}
    json.dump(summary, open(os.path.join(PUB, 'field_links_summary.json'), 'w'), indent=1, ensure_ascii=False)
    print({k: v for k, v in summary.items() if k != 'fields'})
    for f, p in sorted(per.items(), key=lambda x: -sum(x[1]['both_models'].values()))[:12]:
        print(f, p['both_models'], p['one_model_of_two'])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('command', choices=['ask', 'tables']); ap.add_argument('--seconds', type=int, default=150); ap.add_argument('--source', default='published', choices=['published', 'mainline', 'concepts'])
    a = ap.parse_args()
    run(a.seconds, a.source) if a.command == 'ask' else tables()
