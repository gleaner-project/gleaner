"""Test whether a theorem found in the catalogue helps to prove a fact of an applied field in Lean. This step calls models.

The theorems were written for the proof, and their wording often differs from the wording of a field. A reader who has found a
theorem still has to connect it to the problem at hand. Here a model plays this reader: it proves a fact, stated in the wording
of the field, once by itself and once with the theorem of the catalogue at hand. The difference is what the theorem adds.

    modal deploy scripts/usefulness_lean.py
    GLEANER_STATEMENTS=<statements.jsonl> python scripts/usefulness_test.py step       repeat until every run is done
    python scripts/usefulness_test.py export                                           writes results/usefulness_test/
    python scripts/usefulness_test.py summary                                          no model; reads and writes the same folder

The rules were fixed before the runs:

1. Facts: every fact with a full statement in the catalogue (23), and 30 drawn at random from the 90 that have only a special
   case. The two groups are reported apart.
2. The Lean statement of a fact is written first, by GPT-6.2 Sol from the sentence alone, without the theorems of the catalogue.
   It counts when Lean compiles it and Claude Opus 5.5 judges that it says the same as the sentence, within five rounds.
3. Each fact is then proved under two conditions, with the same statement, the same request and at most six attempts, in which
   Lean's errors go back to the model: with Mathlib alone, or with the theorems (at most two) that the catalogue lists for the
   fact, which stand in the file as established theorems with the conditions that their source files declare.
4. Two models write the proofs, GPT-6.2 Sol and Claude Haiku 5.5.
5. A fact is proved when Lean compiles the proof, the proof has no `sorry`, and it uses no axiom beyond Lean's three standard ones.

usefulness_repeats.py repeats the proofs of the 23 facts five times with GPT-6.2 Sol, by the same rules.

The state file (GLEANER_USEFULNESS_STATE, default ~/usefulness_state.json) holds source text of the consolidated version, which
has no licence, and stays outside the repository; the exported files hold the statements and proofs that the models wrote.
"""
import collections
import concurrent.futures as cf
import glob
import json
import math
import os
import random
import re
import statistics
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bridge_full_statements as b  # noqa: E402

OUT = os.path.join(b.ROOT, 'results', 'usefulness_test')
P = os.environ.get('GLEANER_USEFULNESS_STATE', os.path.expanduser('~/usefulness_state.json'))
T0 = time.time()
LIMIT = float(os.environ.get('SECONDS_FOR_CALLS', 160))   # model calls of one step stop after this many seconds
MODELS = {'gpt-6.2-sol': ('openai/gpt-6.2-sol', {'effort': 'medium'}, (2.0, 10.0)), 'claude-haiku-5.5': ('anthropic/claude-haiku-5.5', {'effort': 'medium'}, (0.1, 0.5))}
OPUS = ('anthropic/claude-opus-5.5', {'effort': 'medium'}, (4.0, 20.0)); ST_ROUNDS, TRIES = 5, 6
PREFIX = 'rh-alpoge-0ca81d6'
STATE_SYS = '''You write Lean 4 statements against Mathlib. You are given a fact that an applied field relies on, written as a sentence. Write it as the statement of a theorem:

theorem gleaner_fact <binders> : <type> := by sorry

Rules. The statement must say what the sentence says, in full: the hypotheses the sentence states and no others, and its whole conclusion. If the sentence is imprecise, take the standard textbook reading. Use Mathlib's definitions where they exist and spell out what Mathlib lacks inside the statement; you cannot add definitions or other declarations. The file has `import Mathlib` and `autoImplicit false` and opens no namespace, so write full names (for example `Real.sqrt`, `MeasureTheory.volume`) and use no notation that needs an `open`; big operators and matrix literals are available.

Answer with one JSON object:
{"statement": "<binders> : <type>", "note": "<one sentence on the choices you made>"}'''
PROVE_SYS = '''You write Lean 4 proofs against Mathlib. You are given a fact and its Lean statement. Write a complete tactic proof of exactly this statement:

theorem gleaner_fact <binders> : <type> := by
  <your proof>

You may not change the statement and may not use sorry, new axioms or native_decide. The file has `import Mathlib` and `autoImplicit false` and opens no namespace. You cannot add other declarations; prove what you need inside the proof with `have`. When the message shows theorems that are already in the file, you may use them by name like any theorem of Mathlib.

Answer with one JSON object:
{"proof": "<the tactic proof; separate lines with \\n>", "note": "<one sentence: the idea of the proof>"}'''

def ask(model, effort, price, system, user, max_tokens):
    body = {'model': model, 'max_tokens': max_tokens, 'usage': {'include': True}, 'reasoning': effort, 'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    for k in range(3):
        left = LIMIT - (time.time() - T0)
        if left < 15: return 'late', 0
        try:
            req = urllib.request.Request(b.ENDPOINT, data=json.dumps(body).encode(), headers={'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=left).read()); u = r.get('usage') or {}
            cost = u.get('cost') or ((u.get('prompt_tokens') or 0) * price[0] + (u.get('completion_tokens') or 0) * price[1]) / 1e6
            t = (r['choices'][0]['message'].get('content') or '').strip()
            try: return json.loads(t[t.find('{'): t.rfind('}') + 1], strict=False), cost
            except json.JSONDecodeError: return None, cost
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403): raise SystemExit(f'endpoint refused: {e.code}')
            time.sleep(3 + 3 * k)
        except Exception: time.sleep(2)
    return 'late', 0

def save():
    json.dump(st, open(P + '.new', 'w', encoding='utf-8'), ensure_ascii=False); os.replace(P + '.new', P)
def start():
    statements = {(r['file'], r['line']): r['statement'] for r in map(json.loads, open(os.environ['GLEANER_STATEMENTS'], encoding='utf-8'))}
    needs, cards = {}, collections.defaultdict(list)
    for f in sorted(glob.glob(b.PACKS + '/*.needs.json')):
        d = json.load(open(f, encoding='utf-8'))
        for n in d['needs']:
            if n['answer'] in ('full statement', 'special case'):
                needs[f"{d['field']}:{n['need']}"] = {'field_name': d['name'], 'group': n['answer'], 'text': n['text'], 'precise': (n.get('check_of_the_sentence') or {}).get('precise_statement') or ''}
    for f in sorted(glob.glob(b.PACKS + '/*.jsonl')):
        if f.endswith('.route.jsonl'): continue
        for r in map(json.loads, open(f, encoding='utf-8')):
            k = f"{r['field']}:{r['need']}"
            if k in needs and r['relation'] == needs[k]['group']:
                c = list(b.card_location(r['card']))
                if tuple(c) in statements and c not in cards[k]: cards[k].append(c)
    full = [k for k in needs if needs[k]['group'] == 'full statement']; spec = sorted(k for k in needs if needs[k]['group'] == 'special case')
    pick = full + sorted(random.Random(20261230).sample(spec, 30)); print(len(full), 'full', len(spec), 'special; sampled', len(pick) - len(full))
    return {k: {**needs[k], 'cards': cards[k][:2], 'card_statements': [statements[tuple(c)] for c in cards[k][:2]], 'signature': None, 'sig_call': None,
                'st_history': [], 'st_call': None, 'statement': None, 'excluded': False, 'runs': {}} for k in pick}


def lines(proof):
    return sum(1 for x in proof.split('\n') if x.strip())


def export(st):
    """The public files: no source text of the artifact."""
    os.makedirs(OUT, exist_ok=True)
    facts = [{'field': k.split(':')[0], 'need': k.split(':')[1], 'group': s['group'], 'fact': s['text'], 'precise_statement': s['precise'],
              'cards': [f"{PREFIX}:{f}:{ln}" for f, ln in s['cards']], 'lean_statement': s['statement'], 'rounds': len(s['st_history'])}
             for k, s in st.items()]
    json.dump(facts, open(os.path.join(OUT, 'facts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    with open(os.path.join(OUT, 'runs.jsonl'), 'w', encoding='utf-8') as fh:
        for k, s in st.items():
            for name, r in s['runs'].items():
                m, c = name.split('|')
                h = r['history'][-1]
                fh.write(json.dumps({'field': k.split(':')[0], 'need': k.split(':')[1], 'group': s['group'], 'model': MODELS[m][0],
                                     'condition': c + ' the theorems of the catalogue', 'proved': bool(h.get('proved')), 'attempts': len(r['history']),
                                     'cost_usd': round(sum(x['cost_usd'] for x in r['history']), 5),
                                     'uses_the_theorem': 'gleaner_card' in h['proof'], 'proof': h['proof'] if h.get('proved') else ''},
                                    ensure_ascii=False) + '\n')
    json.dump({'statements_usd': round(sum(x['cost_usd'] + x.get('judge_cost_usd', 0) for s in st.values() for x in s['st_history']), 2)},
              open(os.path.join(OUT, 'statement_cost.json'), 'w', encoding='utf-8'))


def summary():
    runs = [json.loads(x) for x in open(os.path.join(OUT, 'runs.jsonl'), encoding='utf-8')]
    rows = []
    for group in ('full statement', 'special case'):
        for m in MODELS:
            of = {c: {(r['field'], r['need']): r for r in runs if r['group'] == group and r['model'] == MODELS[m][0]
                      and r['condition'].startswith(c + ' ')} for c in ('with', 'without')}
            w, o = of['with'], of['without']
            only_w, only_o = [k for k in w if w[k]['proved'] and not o[k]['proved']], [k for k in w if o[k]['proved'] and not w[k]['proved']]
            n, few = len(only_w) + len(only_o), min(len(only_w), len(only_o))
            rows.append({'facts_have': group, 'model': MODELS[m][0], 'facts': len(w), 'proved_with': sum(r['proved'] for r in w.values()),
                         'proved_without': sum(r['proved'] for r in o.values()), 'proved_only_with': [':'.join(k) for k in only_w],
                         'proved_only_without': [':'.join(k) for k in only_o],
                         'mcnemar_exact_p': round(min(1, 2 * sum(math.comb(n, i) for i in range(few + 1)) / 2 ** n), 3) if n else 1,
                         'proofs_that_use_the_theorem': sum(r['proved'] and r['uses_the_theorem'] for r in w.values()),
                         'attempts_with': sum(r['attempts'] for r in w.values()), 'attempts_without': sum(r['attempts'] for r in o.values()),
                         'cost_usd_with': round(sum(r['cost_usd'] for r in w.values()), 2), 'cost_usd_without': round(sum(r['cost_usd'] for r in o.values()), 2)})
    cost = json.load(open(os.path.join(OUT, 'statement_cost.json')))['statements_usd']
    json.dump({'what': __doc__.split('\n')[0].replace(' This step calls models.', ''), 'attempts_at_most': TRIES, 'rows': rows,
               'cost_usd_statements': cost, 'cost_usd': round(cost + sum(r['cost_usd'] for r in runs), 2)},
              open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    for r in rows:
        print(r)


def fact(s):
    return (f"Field: {s['field_name']}\nFact: {s['text']}\n"
            + (f"A checked, more precise wording of the fact: {s['precise']}\n" if s['precise'] else ''))


def request_for_a_proof(s, condition, history):
    """The message that asks for a proof: the same under both conditions, except for the theorems of the catalogue."""
    u = fact(s) + f"\nLean statement (binders and type):\n{s['statement']}\n"
    if condition == 'with':
        u += '\nThese theorems are already in the file. As written, and with every argument as Lean shows it:\n' + '\n\n'.join(
            f"gleaner_card_{i + 1}\n{re.sub(r' := by sorry$', '', re.sub(r'theorem [^ :({⦃[]+', f'theorem gleaner_card_{i + 1}', t, count=1))}"
            f"\n{(s['signature'] + ['', ''])[i]}" for i, t in enumerate(s['card_statements'])) + '\n'
    if history:
        u += ('\nYour previous proof:\n' + history[-1]['proof'] + '\nLean reported:\n'
              + '\n'.join(history[-1]['errors'] or ['(no usable answer)']) + '\nRevise the proof.\n')
    return u


def record_check(run, condition, r):
    """Write Lean's answer on the last proof of a run into its history (rule 5)."""
    h = run['history'][-1]
    run['call'] = None
    if r.get('infra'):      # the compiler itself failed: the attempt is made again
        run['history'].pop()
        return
    bad = re.search(r'\b(sorry|admit|native_decide|axiom)\b', h['proof'])
    extra = set(r['axioms'] or ['?']) - {'propext', 'Classical.choice', 'Quot.sound'}
    if 'gleaner_card' in h['proof'] and condition == 'with':     # the theorems stand in the file without their proofs
        extra -= {'sorryAx'}
    ok = r['compiles'] and not r['uses_sorry'] and not bad and not extra
    h.update({'proved': bool(ok), 'errors': r['errors'] or ([] if ok else ['the proof uses sorry or an axiom that is not allowed'])})
    run['done'] = bool(ok) or len(run['history']) >= TRIES


def record_answer(s, run, condition, a, cost, lean):
    """Add the proof that a model wrote to the history of a run and send it to Lean."""
    p = a.get('proof') if isinstance(a, dict) else None
    ok = isinstance(p, str) and p.strip() != ''
    run['history'].append({'proof': p if ok else '', 'note': a.get('note', '') if isinstance(a, dict) else '', 'cost_usd': cost,
                           **({} if ok else {'proved': False, 'errors': ['no usable answer']})})
    if ok:
        run['call'] = lean.spawn({'mode': 'fact', 'cards': s['cards'] if condition == 'with' else [], 'statement': s['statement'], 'proof': p}).object_id
    else:
        run['done'] = len(run['history']) >= TRIES


def got(call):
    """Lean's answer to a call, or None while the call is running."""
    import modal
    try: return modal.FunctionCall.from_id(call).get(timeout=0.2)
    except (TimeoutError, modal.exception.TimeoutError): return None
    except Exception as e: return {'compiles': False, 'errors': ['compiler call failed: ' + type(e).__name__], 'infra': True}


def do(j):
    """One request to a model: write a statement, judge a statement, or prove."""
    s = st[j[1]]
    if j[0] == 'state':
        u = fact(s); h = s['st_history'][-1] if s['st_history'] else None
        if h: u += '\nYour previous statement:\n' + h['statement'] + '\n' + ('Lean reported:\n' + '\n'.join(h['errors']) if not h.get('compiles') else f"It compiles, but a reader judged it {h['verdict']}: {h['reason']}") + '\nRevise the statement.\n'
        return j, ask(*MODELS['gpt-6.2-sol'], STATE_SYS, u, 12000)
    if j[0] == 'judge':
        return j, ask(*OPUS, b.CHECK_SYSTEM, f"Sentence: {s['text']}\n" + (f"A checked, more precise wording: {s['precise']}\n" if s['precise'] else '') + f"\nLean statement (binders and type):\n{s['st_history'][-1]['statement']}\n", 5000)
    m, c = j[2].split('|')
    return j, ask(*MODELS[m], PROVE_SYS, request_for_a_proof(s, c, s['runs'][j[2]]['history']), 20000)


def step():
    """Collect what Lean has answered, send the next requests to the models, and print where the test stands."""
    import modal
    save()
    lean = modal.Function.from_name(os.environ.get('GLEANER_USEFULNESS_APP', 'gleaner-usefulness'), 'lean')
    # collect
    calls = []
    for k, s in st.items():
        if s['sig_call']: calls.append((s['sig_call'], ('sig', k)))
        if s['st_call']: calls.append((s['st_call'], ('st', k)))
        for rk, r in s['runs'].items():
            if r['call']: calls.append((r['call'], ('run', k, rk)))
    with cf.ThreadPoolExecutor(24) as ex: res = list(ex.map(lambda c: (c[1], got(c[0])), calls))
    for w, r in res:
        if r is None: continue
        s = st[w[1]]
        if w[0] == 'sig': s['sig_call'] = None; s['signature'] = r.get('signature') or []; s['sig_errors'] = (r.get('errors_before') or []) + (r.get('errors') or [])
        elif w[0] == 'st': s['st_call'] = None; s['st_history'][-1].update({'compiles': r['compiles'], 'errors': (r.get('errors_before') or []) + r['errors']})
        else: record_check(s['runs'][w[2]], w[2].split('|')[1], r)
    save()
    # next actions
    jobs = []
    for k, s in st.items():
        if s['signature'] is None and not s['sig_call']:
            s['sig_call'] = lean.spawn({'mode': 'signature', 'cards': s['cards']}).object_id
        if not s['statement'] and not s['excluded'] and not s['st_call']:
            h = s['st_history'][-1] if s['st_history'] else None
            if h and h.get('compiles') and 'verdict' not in h: jobs.append(('judge', k))
            elif len(s['st_history']) >= ST_ROUNDS: s['excluded'] = True
            else: jobs.append(('state', k))
    ready = all(s['statement'] or s['excluded'] for s in st.values()) and all(s['signature'] is not None for s in st.values())
    if ready:
        for k, s in st.items():
            if s['excluded']: continue
            for m in MODELS:
                for c in ('without', 'with'):
                    x = s['runs'].setdefault(f'{m}|{c}', {'history': [], 'call': None, 'done': False})
                    if not x['done'] and not x['call']: jobs.append(('prove', k, f'{m}|{c}'))
    save(); random.shuffle(jobs)
    late = 0
    with cf.ThreadPoolExecutor(48) as ex:
        for fu in cf.as_completed([ex.submit(do, j) for j in jobs]):
            j, (a, cost) = fu.result(); s = st[j[1]]
            if a == 'late': late += 1; continue
            if j[0] == 'state':
                t = a.get('statement') if isinstance(a, dict) else None; ok = isinstance(t, str) and ':' in t
                s['st_history'].append({'statement': t if ok else '', 'cost_usd': cost, **({} if ok else {'compiles': False, 'errors': ['no usable answer']})})
                if ok: s['st_call'] = lean.spawn({'mode': 'statement', 'statement': t.strip(), 'proof': 'sorry'}).object_id
            elif j[0] == 'judge':
                v = a if isinstance(a, dict) and 'verdict' in a else {'verdict': 'no answer', 'reason': ''}
                s['st_history'][-1].update({'verdict': v['verdict'], 'reason': v.get('reason', ''), 'judge_cost_usd': cost})
                if v['verdict'] == 'faithful': s['statement'] = s['st_history'][-1]['statement'].strip()
            else: record_answer(s, s['runs'][j[2]], j[2].split('|')[1], a, cost, lean)
            save()
    save()
    runs = [r for s in st.values() for r in s['runs'].values()]
    print('statements', sum(bool(s['statement']) for s in st.values()), 'excluded', sum(s['excluded'] for s in st.values()), 'signatures', sum(s['signature'] is not None for s in st.values()), 'of', len(st), '| jobs', len(jobs), 'late', late,
          '| runs done', sum(r['done'] for r in runs), 'of', len(runs), 'proved', {m + '|' + c: sum(bool(s['runs'].get(m + '|' + c, {}).get('history') and s['runs'][m + '|' + c]['history'][-1].get('proved')) for s in st.values()) for m in MODELS for c in ('without', 'with')} if runs else '',
          '| usd', round(sum(h['cost_usd'] + h.get('judge_cost_usd', 0) for s in st.values() for h in s['st_history']) + sum(h['cost_usd'] for r in runs for h in r['history']), 2), '| s', round(time.time() - T0))


if __name__ == '__main__':
    if sys.argv[1:] == ['summary']:
        summary()
        sys.exit()
    st = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else start()
    if sys.argv[1:] == ['export']:
        export(st)
        summary()
    else:
        step()
