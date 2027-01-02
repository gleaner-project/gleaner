"""Repeat the proofs of the usefulness test, to measure how often a model proves each fact. This step calls a model.

In usefulness_test.py each model proves each fact once under each condition. A model that proves a fact once may fail the next
time, so here GPT-6.2 Sol proves each of the 23 facts that have a full statement five more times under each condition.

    modal deploy scripts/usefulness_lean.py
    python scripts/usefulness_repeats.py run [seconds]     runs for this many seconds (default 170); repeat until every run is done
    python scripts/usefulness_repeats.py export            writes results/usefulness_test/repeats.jsonl
    python scripts/usefulness_repeats.py summary           no model; reads the results, writes repeats_summary.json

The rules were fixed before the runs:

1. The facts, their Lean statements, the theorems of the catalogue, the request, the six attempts at most and the check by Lean
   are those of usefulness_test.py.
2. 23 facts, two conditions (with Mathlib alone, and with the theorems of the catalogue as well) and five runs: 230 runs.
3. The main result uses these new runs alone. For each fact it takes the share of the five runs that prove it under each
   condition, and the difference of the two shares. It reports the mean of the 23 differences, its 95% interval from a bootstrap
   over the facts (100,000 samples), and a two-sided sign-flip test over all sign patterns of the differences.
4. Further results: facts proved at least once and every time, attempts, cost, proofs that use the theorem, the same analysis
   with the first run of usefulness_test.py added, and with the three facts that state Fermat's little theorem counted as one.
5. A request without an answer (time limit, network) is sent again and is no attempt; an answer that cannot be used is one.
6. The main result is computed when all runs are done, and every result is reported.

The run reads the state file of usefulness_test.py (GLEANER_USEFULNESS_STATE) and keeps its own
(GLEANER_USEFULNESS_REPEATS_STATE, default ~/usefulness_repeats_state.json). Both hold source text of the consolidated version,
which has no licence, and stay outside the repository; the exported file holds the proofs that the model wrote.
"""
import concurrent.futures as cf
import itertools
import json
import os
import random
import statistics
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import usefulness_test as t  # noqa: E402

P = os.environ.get('GLEANER_USEFULNESS_REPEATS_STATE', os.path.expanduser('~/usefulness_repeats_state.json'))
RUNS_FILE, SUMMARY_FILE = os.path.join(t.OUT, 'repeats.jsonl'), os.path.join(t.OUT, 'repeats_summary.json')
MODEL, REPEATS, CONDITIONS = 'gpt-6.2-sol', 5, ('without', 'with')
NAME = {c: c + ' the theorems of the catalogue' for c in CONDITIONS}
FERMAT = ('algorithms:D3', 'computer-algebra:C3', 'formal-verification:B2')
SEED, SAMPLES = 20270101, 100000


def load():
    if os.path.exists(P):
        return json.load(open(P, encoding='utf-8'))
    first = json.load(open(t.P, encoding='utf-8'))
    keep = ('field_name', 'group', 'text', 'precise', 'cards', 'card_statements', 'signature', 'statement')
    return {k: {**{f: s[f] for f in keep}, 'runs': {f'{i}|{c}': {'history': [], 'call': None, 'done': False}
                                                    for i in range(1, REPEATS + 1) for c in CONDITIONS}}
            for k, s in first.items() if s['group'] == 'full statement'}


def save(st):
    json.dump(st, open(P + '.new', 'w', encoding='utf-8'), ensure_ascii=False)
    os.replace(P + '.new', P)


def run(seconds):
    """Ask for proofs and check them with Lean until every run is done or the time is over."""
    import modal
    st, end, waiting = load(), time.time() + seconds, {}
    t.LIMIT = seconds
    lean = modal.Function.from_name(os.environ.get('GLEANER_USEFULNESS_APP', 'gleaner-usefulness'), 'lean')
    every = [(k, rk) for k, s in st.items() for rk in s['runs']]
    at = lambda key: st[key[0]]['runs'][key[1]]
    condition = lambda key: key[1].split('|')[1]
    with cf.ThreadPoolExecutor(40) as models, cf.ThreadPoolExecutor(24) as checks:
        while not all(at(key)['done'] for key in every):
            sent = [key for key in every if at(key)['call']]
            for key, r in zip(sent, checks.map(lambda key: t.got(at(key)['call']), sent)):
                if r is not None:
                    t.record_check(at(key), condition(key), r)
            if time.time() < end - 90:      # a request that starts later would often be cut off
                for key in random.sample(every, len(every)):
                    if not at(key)['done'] and not at(key)['call'] and key not in waiting.values():
                        text = t.request_for_a_proof(st[key[0]], condition(key), at(key)['history'])
                        waiting[models.submit(t.ask, *t.MODELS[MODEL], t.PROVE_SYS, text, 20000)] = key
            for f in cf.wait(list(waiting), timeout=3, return_when=cf.FIRST_COMPLETED)[0] if waiting else ():
                key = waiting.pop(f)
                answer, cost = f.result()
                if answer != 'late':
                    t.record_answer(st[key[0]], at(key), condition(key), answer, cost, lean)
            save(st)
            if not waiting:
                if time.time() > end:
                    break
                time.sleep(3)
    print('runs done', sum(at(key)['done'] for key in every), 'of', len(every), '| attempts', sum(len(at(key)['history']) for key in every),
          '| usd', round(sum(h['cost_usd'] for key in every for h in at(key)['history']), 2))


def export():
    """The public file: one line for each run, without source text of the artifact."""
    st = load()
    if not all(r['done'] for s in st.values() for r in s['runs'].values()):
        sys.exit('The runs are not finished.')
    with open(RUNS_FILE, 'w', encoding='utf-8') as fh:
        for k, s in st.items():
            for c in CONDITIONS:
                for i in range(1, REPEATS + 1):
                    h = s['runs'][f'{i}|{c}']['history']
                    fh.write(json.dumps({'field': k.split(':')[0], 'need': k.split(':')[1], 'group': s['group'], 'model': t.MODELS[MODEL][0],
                                         'condition': NAME[c], 'repeat': i, 'proved': bool(h[-1].get('proved')), 'attempts': len(h),
                                         'cost_usd': round(sum(x['cost_usd'] for x in h), 5), 'uses_the_theorem': 'gleaner_card' in h[-1]['proof'],
                                         'proof': h[-1]['proof'] if h[-1].get('proved') else ''}, ensure_ascii=False) + '\n')


def analyse(d):
    """Mean of the differences, bootstrap interval over the facts, and sign-flip test over all sign patterns."""
    rng = random.Random(SEED)
    means = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(SAMPLES))
    size = [abs(x) for x in d if abs(x) > 1e-12]
    hits = sum(abs(sum(a * b for a, b in zip(size, signs))) >= abs(sum(d)) - 1e-9 for signs in itertools.product((1, -1), repeat=len(size)))
    return {'facts': len(d), 'facts_with_a_difference': len(size), 'mean_difference_points': round(100 * statistics.mean(d), 1),
            'interval_95_points': [round(100 * means[int(.025 * SAMPLES)], 1), round(100 * means[int(.975 * SAMPLES) - 1], 1)],
            'sign_flip_p': round(hits / 2 ** len(size), 3)}


def summary():
    runs = [json.loads(x) for x in open(RUNS_FILE, encoding='utf-8')]
    first = [r for r in map(json.loads, open(os.path.join(t.OUT, 'runs.jsonl'), encoding='utf-8'))
             if r['group'] == 'full statement' and r['model'] == t.MODELS[MODEL][0]]
    text = {f"{f['field']}:{f['need']}": f['fact'] for f in json.load(open(os.path.join(t.OUT, 'facts.json'), encoding='utf-8'))}
    facts = list(dict.fromkeys(f"{r['field']}:{r['need']}" for r in runs))

    def proved(rows, k, c):
        return sum(r['proved'] for r in rows if f"{r['field']}:{r['need']}" == k and r['condition'] == NAME[c])
    n = {k: {c: proved(runs, k, c) for c in CONDITIONS} for k in facts}
    of = {c: [r for r in runs if r['condition'] == NAME[c]] for c in CONDITIONS}
    d = {k: (v['with'] - v['without']) / REPEATS for k, v in n.items()}
    with_first = [(n[k]['with'] + proved(first, k, 'with') - n[k]['without'] - proved(first, k, 'without')) / (REPEATS + 1) for k in facts]
    out = {
        'what': 'How often GPT-6.2 Sol proves each of the 23 facts that have a full statement, in five runs with and without the theorems of the catalogue.',
        'model': t.MODELS[MODEL][0], 'runs_per_fact_and_condition': REPEATS, 'attempts_at_most': t.TRIES,
        'runs': {c: len(of[c]) for c in CONDITIONS}, 'runs_that_prove_the_fact': {c: sum(r['proved'] for r in of[c]) for c in CONDITIONS},
        'share_percent': {c: round(100 * sum(r['proved'] for r in of[c]) / len(of[c]), 1) for c in CONDITIONS},
        'difference': analyse(list(d.values())),
        'facts_with_a_higher_share': {'with': sum(x > 0 for x in d.values()), 'without': sum(x < 0 for x in d.values()), 'equal': sum(x == 0 for x in d.values())},
        'facts_proved_at_least_once': {c: sum(v[c] > 0 for v in n.values()) for c in CONDITIONS},
        'facts_proved_every_time': {c: sum(v[c] == REPEATS for v in n.values()) for c in CONDITIONS},
        'attempts': {c: sum(r['attempts'] for r in of[c]) for c in CONDITIONS},
        'proofs_that_use_the_theorem': sum(r['proved'] and r['uses_the_theorem'] for r in of['with']),
        'cost_usd': {c: round(sum(r['cost_usd'] for r in of[c]), 2) for c in CONDITIONS},
        'difference_with_the_first_run_added': analyse(with_first),
        'difference_with_fermat_counted_once': analyse([x for k, x in d.items() if k not in FERMAT] + [statistics.mean(d[k] for k in FERMAT)]),
        'facts': [{'field': k.split(':')[0], 'need': k.split(':')[1], 'fact': text[k], 'proved_without': n[k]['without'], 'proved_with': n[k]['with']} for k in facts]}
    json.dump(out, open(SUMMARY_FILE, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in out.items() if k != 'facts'}, indent=1))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'run':
        run(float(sys.argv[2]) if len(sys.argv) > 2 else 170)
    elif what == 'export':
        export()
    elif what == 'summary':
        summary()
    else:
        sys.exit(__doc__)
