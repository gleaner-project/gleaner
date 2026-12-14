"""Compile the short proofs that lookup_library.py collected: a proof that compiles certifies that the base library has the fact.

    python lookup_compile.py spawn      send the proofs to the function `attempt` of the Modal app of run_on_modal.py (GLEANER_APP, default gleaner)
    python lookup_compile.py poll       read the result, write lookup_result.json
"""
import collections, gzip, json, os, sys, modal
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'riemann-hypothesis-alpoge-0ca81d6', '')
ans = {}
for l in open('lookup_answers.jsonl'):
    d = json.loads(l); ans[d['id']] = d
cards = {c['id']: c for c in map(json.loads, gzip.open(B + 'cards.jsonl.gz', 'rt')) if c['id'] in ans}
key = lambda c: f"{c['file']}:{c['line_start']}"
if sys.argv[1] == 'spawn':
    given = {key(cards[i]): a['answer']['proof'] for i, a in ans.items() if isinstance(a['answer'].get('proof'), str) and a['answer']['proof'].lstrip().startswith(':=')}
    files = sorted({k.rsplit(':', 1)[0] for k in given}); only = [[k.rsplit(':', 1)[0], int(k.rsplit(':', 1)[1])] for k in given]
    c = modal.Function.from_name(os.environ.get('GLEANER_APP', 'gleaner'), 'attempt').spawn('lookup', files, only, given)
    json.dump({'call': c.object_id, 'keys': sorted(given)}, open('lookup_call.json', 'w'))
    print('spawned', c.object_id, 'proofs', len(given), 'files', len(files))
else:
    c = json.load(open('lookup_call.json'))
    try:
        label, rows, secs = modal.FunctionCall.from_id(c['call']).get(timeout=120)
    except TimeoutError:
        print('still running'); sys.exit()
    verdict = {f"{r['file']}:{r['line']}": (r['proof'], r['error']) for r in rows}
    tg = json.load(open('lookup_targets.json')); out = []
    for i, a in ans.items():
        k = key(cards[i]); v = verdict.get(k, (None, None))
        out.append({'id': i, 'name': cards[i]['name'], 'field_relation': tg[i]['relation'], 'read': tg[i]['read'], 'overlap': cards[i].get('overlap'),
                    'library_name': a['answer'].get('library_name'), 'relation': a['answer'].get('relation'), 'note': a['answer'].get('note'),
                    'proof_given': k in c['keys'], 'proof_compiles': v[0] == 'compiles', 'error': (v[1] or '')[:300]})
    json.dump({'seconds': secs, 'cost_of_asking': round(sum(a['cost'] for a in ans.values()), 2), 'cards': out}, open('lookup_result.json', 'w'), ensure_ascii=False, indent=1)
    print('container seconds', secs, '| asked', len(out), '| proofs given', sum(o['proof_given'] for o in out), '| compile', sum(o['proof_compiles'] for o in out))
    for rel in ('direct', 'special_case'):
        s = [o for o in out if o['field_relation'] == rel]
        print(rel, len(s), 'model says in library', sum(o['relation'] != 'none' for o in s), 'certified', sum(o['proof_compiles'] for o in s), '| read against the statement:', sum(o['read'] for o in s), 'certified among read', sum(o['proof_compiles'] and o['read'] for o in s))
    print('certified by earlier overlap verdict:', collections.Counter(o['overlap'] for o in out if o['proof_compiles']))
    print('errors of failed proofs:', collections.Counter((o['error'].split(':')[0][:40] if o['error'] else 'none') for o in out if o['proof_given'] and not o['proof_compiles']).most_common(6))
