"""Use tags from the side of the field that would use a result (the model part of step 4, tag).

A statement of pure mathematics rarely says who could use it. People in an applied field,
however, can say which mathematical facts they rely on. A field profile lists those needs in
the field's own words. Each need is searched in the catalogue, and two models judge whether a
result answers the need. A card then carries a use tag that names the field and the need, and
the field gets a page that lists, need by need, the results the catalogue holds for it.

Commands:
    python field_bridge.py queries <profile.json> <out queries.json>
        A model restates every need as a precise statement, a Lean statement and library names.
    python field_bridge.py hits <queries.json> <cards.jsonl> <out hits.json> [-k 5]
        Candidates by word search over the cards (no GPU). A vector search of the same queries
        (search_index_on_modal.py) writes the same format and can be used in its place.
    python field_bridge.py judge <profile.json> <queries.json> <hits.json> <cards.jsonl> <out uses.jsonl>
                                 [--statements statements.jsonl] [--top 5] [--more-hits hits.json ...]
        Two models judge every candidate. Output: {"id", "use": [...]} per card with a use.
    python field_bridge.py page <profile.json> <uses.jsonl> <cards.jsonl> <out page.md>

profile.json: {"field": ..., "version": ..., "needs": [{"id", "area", "need"}]}
The model calls go to an OpenAI-compatible endpoint (default: OpenRouter, key in OPENROUTER_API_KEY).
`queries` and `judge` can be run again until nothing is left.
"""
import argparse
import collections
import concurrent.futures
import gzip
import json
import os
import time
import urllib.error
import urllib.request

RESTATE = ('The user message describes a mathematical fact that practitioners of an applied field rely on, in their '
           'words. Answer with JSON only: {"statement": "<the fact in one or two precise sentences of mathematical '
           'language>", "lean": "<one Lean 4 theorem statement in Mathlib style for it; statement only, no proof>", '
           '"names": [<up to 8 Mathlib identifiers such a statement would contain>]}.')
JUDGE = ('You decide whether a mathematical statement from a library answers a need of an applied field. You get the '
         'NEED, a fact that people working in that field rely on, and a CANDIDATE, a statement from the library with a '
         'plain-language description.\n'
         'Answer with JSON only: {"relation": "direct" | "special_case" | "tool" | "background" | "unrelated", '
         '"reason": "<at most 20 words>"}.\n'
         'direct: the candidate states the needed fact in the generality asked for, or in greater generality.\n'
         'special_case: the candidate states the needed fact under extra restrictions, or states a part of it.\n'
         'tool: not the needed fact itself, but a lemma that someone proving or applying the needed fact would use.\n'
         'background: the same area of mathematics, without a specific connection to the need.\n'
         'unrelated: otherwise.')
MODELS = [('anthropic/claude-haiku-5.5', {'enabled': False}), ('openai/gpt-6-luna', {'effort': 'minimal'})]
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
USEFUL = ('direct', 'special_case', 'tool')


def ask(model, reasoning, system, user):
    body = {'model': model, 'temperature': 0, 'max_tokens': 1400, 'usage': {'include': True}, 'reasoning': reasoning,
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user[:9000]}]}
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
        except Exception:  # noqa: BLE001  (a failed item is retried on the next run)
            time.sleep(1)
    return None, 0


def read_cards(path):
    opener = gzip.open if str(path).endswith('.gz') else open
    with opener(path, 'rt') as fh:
        return [json.loads(line) for line in fh if line.strip()]


def queries(args):
    profile = json.load(open(args.profile))
    have = {q['id']: q for q in json.load(open(args.out))} if os.path.exists(args.out) else {}
    todo = [n for n in profile['needs'] if n['id'] not in have]
    with concurrent.futures.ThreadPoolExecutor(16) as pool:
        for need, (a, _) in zip(todo, pool.map(lambda n: ask(*MODELS[0], RESTATE, n['need']), todo)):
            if a:
                have[need['id']] = {'id': need['id'], 'need': need['need'], 'statement': a.get('statement', ''),
                                    'lean': a.get('lean', ''), 'names': a.get('names', []),
                                    'text': f"{need['need']} {a.get('statement', '')}\n{a.get('lean', '')}"}
    json.dump([have[n['id']] for n in profile['needs'] if n['id'] in have], open(args.out, 'w'), ensure_ascii=False, indent=1)
    print(f"{len(have)} of {len(profile['needs'])} needs restated")


def hits(args):
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from search_cards import Index
    index = Index(args.cards)
    where = {c['id']: i for i, c in enumerate(index.cards)}
    out = []
    for q in json.load(open(args.queries)):
        text = f"{q['need']} {q['statement']} {' '.join(q['names'])}"
        out.append([[where[c['id']], c['file'], c['line_start'], c['name'], s, s] for s, c in index.search(text, args.k)])
    json.dump({'hits': out, 'search': 'words'}, open(args.out, 'w'))
    print(len(out), 'queries searched by words')


def judge(args):
    profile = json.load(open(args.profile))
    qs, hit = json.load(open(args.queries)), [rows[:args.top] for rows in json.load(open(args.hits))['hits']]
    for path in args.more_hits:   # candidates of a second search are added to those of the first
        for rows, more in zip(hit, json.load(open(path))['hits']):
            rows += [r for r in more[:args.top] if r[0] not in {x[0] for x in rows}]
    cards = read_cards(args.cards)
    statement = {}
    if args.statements:
        for line in open(args.statements):
            d = json.loads(line); statement[f"{d['file']}:{d['line']}"] = d['statement']
    store_path = args.out + '.answers'
    store = {}
    if os.path.exists(store_path):
        for line in open(store_path):
            r = json.loads(line); store[r['key']] = r
    jobs = []
    for q, rows in zip(qs, hit):
        for row in rows:
            c = cards[row[0]]
            k = f"{c['file']}:{c['line_start']}"
            text = (f"NEED\n{q['need']}\n\nCANDIDATE\n{c['name']}\n{statement.get(k, '')[:3000]}\n"
                    f"Description: {c.get('gloss', '')}")
            for model, reasoning in MODELS:
                key = f"{q['id']}|{k}|{model}"
                if key not in store:
                    jobs.append((key, model, reasoning, text))
    spent = 0.0
    with open(store_path, 'a') as out, concurrent.futures.ThreadPoolExecutor(24) as pool:
        for (key, *_), (a, cost) in zip(jobs, pool.map(lambda j: ask(j[1], j[2], JUDGE, j[3]), jobs)):
            spent += cost
            if a:
                store[key] = {'key': key, 'out': a}
                out.write(json.dumps(store[key], ensure_ascii=False) + '\n')
    uses = collections.defaultdict(list)
    for q, rows in zip(qs, hit):
        for row in rows:
            c = cards[row[0]]
            k = f"{c['file']}:{c['line_start']}"
            answers = {m: store.get(f"{q['id']}|{k}|{m}", {}).get('out', {}) for m, _ in MODELS}
            relations = {m: a.get('relation') for m, a in answers.items()}
            if any(r in USEFUL for r in relations.values()):
                both = all(r in USEFUL for r in relations.values())
                uses[k].append({'field': profile['field'], 'need': q['id'], 'level': 1 if both else 2, 'sources': relations,
                                'reason': next(a.get('reason', '') for a in answers.values() if a.get('relation') in USEFUL)})
    with open(args.out, 'w') as out:
        for k, u in uses.items():
            out.write(json.dumps({'id': k, 'use': u}, ensure_ascii=False) + '\n')
    level1 = {u['need'] for us in uses.values() for u in us if u['level'] == 1}
    direct = {u['need'] for us in uses.values() for u in us if all(r == 'direct' for r in u['sources'].values())}
    anyl = {u['need'] for us in uses.values() for u in us}
    print(f"judged {len(store)} answers (new in this run: {len(jobs)}, cost ${spent:.3f}); cards with a use tag: {len(uses)}; "
          f"needs with a result both models call direct: {len(direct)} of {len(qs)}; with a result both models accept: {len(level1)}; "
          f"with a result one model accepts: {len(anyl)}")


def page(args):
    profile = json.load(open(args.profile))
    cards = {f"{c['file']}:{c['line_start']}": c for c in read_cards(args.cards)}
    by_need = collections.defaultdict(list)
    for line in open(args.uses):
        r = json.loads(line)
        for u in r['use']:
            if u['field'] == profile['field']:
                by_need[u['need']].append((u, cards[r['id']]))
    out = [f"# Results for {profile['field']}", '',
           f"Field profile version {profile['version']}. Each need is a mathematical fact that people in the field rely on. "
           'Under it are the results of the catalogue that two models judged to state the fact (direct), to state a restricted '
           'form of it (special_case) or to be a lemma for it (tool). Level 1: both models; level 2: one model. '
           'Where the overlap check has been run, a result is marked **in base library** when a library search proves '
           'it from the base library, **one step** when one step of automation does, and **not found** when neither '
           'does. Not found does not prove that the base library lacks the fact: it may hold it in another form.', '']
    area = None
    for need in profile['needs']:
        if need['area'] != area:
            area = need['area']; out += [f'## {area.capitalize()}', '']
        rows = sorted(by_need.get(need['id'], []), key=lambda x: (x[0]['level'], x[1]['name']))
        out += [f"**{need['id']}.** {need['need']}", '']
        if not rows:
            out += ['No result found.', '']
        for u, c in rows:
            relation = '/'.join(sorted(set(r for r in u['sources'].values() if r)))
            name = f"[`{c['name']}`]({c['link']})" if c.get('link') else f"`{c['name']}`"
            mark = {'in library': '; in base library', 'trivial': '; one step', 'not found by checks': '; not found'}.get(
                c.get('overlap'), '')
            if c.get('overlap') == 'in library' and c.get('library_lemmas'):
                mark += ': ' + ', '.join(f'`{x}`' for x in c['library_lemmas'][:2])
            out.append(f"- {name} (level {u['level']}, {relation}{mark}): {c.get('gloss', '')}")
        out.append('')
    open(args.out, 'w').write('\n'.join(out))
    print('page written:', args.out, '| needs with results:', sum(bool(by_need.get(n['id'])) for n in profile['needs']), 'of', len(profile['needs']))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='command', required=True)
    p = sub.add_parser('queries'); p.add_argument('profile'); p.add_argument('out')
    p = sub.add_parser('hits'); p.add_argument('queries'); p.add_argument('cards'); p.add_argument('out'); p.add_argument('-k', type=int, default=5)
    p = sub.add_parser('judge')
    for a in ('profile', 'queries', 'hits', 'cards', 'out'):
        p.add_argument(a)
    p.add_argument('--statements'); p.add_argument('--top', type=int, default=5); p.add_argument('--more-hits', nargs='*', default=[])
    p = sub.add_parser('page')
    for a in ('profile', 'uses', 'cards', 'out'):
        p.add_argument(a)
    args = ap.parse_args()
    {'queries': queries, 'hits': hits, 'judge': judge, 'page': page}[args.command](args)


if __name__ == '__main__':
    main()
