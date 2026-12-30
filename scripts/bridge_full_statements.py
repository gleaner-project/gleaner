"""Check with Lean that each need answered by a full statement follows from the theorem of the proof. This step calls models.

    GLEANER_STATEMENTS=<statements.jsonl> python scripts/bridge_full_statements.py run [--rounds 3] [--budget 4]   repeat until done
    python scripts/bridge_full_statements.py check       a second model compares each formal statement with the sentence
    python scripts/bridge_full_statements.py summary     no model

For each need whose best answer is a full statement, a model (GPT-6.2 Sol) writes the need as a Lean statement and a
proof of it that may use the theorem of the card, given as the hypothesis `card`. Lean compiles this bridge in the
context of the card's file against the base library alone (the function `bridge` of run_on_modal.py). A failed attempt
goes back to the model with Lean's errors, for at most three rounds per card, and a need with a second card gets a
second try with that card. This script builds the hypothesis from the card's statement, so the model cannot change it.

A bridge that compiles shows that the formal statement follows from the theorem of the card. Whether the formal
statement says what the sentence says is judged by a second model of another vendor (Claude Opus 5.5) and is for people
of the field to confirm. When Lean reports that `card` is unused, the formal statement follows from the base library
alone.

The statements file (written by compile_check_statements.py, one JSON object per line with file, line and statement)
holds source text of the consolidated version, which has no licence. It is sent to the models and is not published:
the output holds the formal statements and proofs that the model wrote, the results and the judgements, and no source
text of the proof.

Writes results/runs/bridge_full_statements.jsonl (one line per need) and results/runs/bridge_full_statements.json.
"""
import argparse
import collections
import concurrent.futures
import csv
import glob
import json
import os
import re
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKS = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6', 'fields', 'packs')
OUT = os.path.join(ROOT, 'results', 'runs')
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
WRITER = ('openai/gpt-6.2-sol', {'effort': 'medium'})
CHECKER = ('anthropic/claude-opus-5.5', {'effort': 'medium'})
OPEN, CLOSE = '([{⦃⟨', ')]}⦄⟩'
# List prices in US dollars per million input and output tokens (OpenRouter, December 2026). Used when a call reports no
# cost, which happens when the account routes the call through its own provider key.
PRICES = {'openai/gpt-6.2-sol': (2.0, 10.0), 'anthropic/claude-opus-5.5': (4.0, 20.0)}

WRITE_SYSTEM = '''You write Lean 4 code against Mathlib. You are given a fact that an applied field relies on, written as a sentence, and a theorem of a large formal proof, given to you as a hypothesis named `card`. Write the fact as a Lean 4 statement and prove it, using `card` where it helps. Lean will compile exactly this:

theorem gleaner_bridge (card : <the hypothesis shown below>)
    <your statement> := by
  <your proof>

Rules. Your statement must say what the sentence says, in full: the hypotheses the sentence states and no others, and its whole conclusion. If the sentence is imprecise, take the standard textbook reading and say so in the note. Use Mathlib's names and notation; declare every variable (autoImplicit is off). Do not use sorry, admit, new axioms or native_decide. The file imports Mathlib and has the open, namespace and variable commands of the file of the theorem.

Answer with one JSON object:
{"statement": "<binders> : <type>", "proof": "<the tactic proof; separate lines with \\n>", "note": "<one sentence: how the fact follows from card, or why card is not needed>"}'''

CHECK_SYSTEM = '''You compare a sentence that states a mathematical fact with a Lean 4 statement that is meant to formalise it. Decide whether the Lean statement says the same as the sentence.

faithful: the same fact, up to the usual conventions of formalisation (for example natural-number subtraction where it does not matter, or a type class in place of a stated structure).
weaker: the Lean statement proves less: an extra hypothesis, a special case, or a weaker conclusion.
stronger: the Lean statement is more general than the sentence and implies it.
different: it states another fact.

Answer with one JSON object: {"verdict": "faithful" or "weaker" or "stronger" or "different", "reason": "<one or two sentences>"}'''


def ask(model, reasoning, system, user, max_tokens=8000):
    body = {'model': model, 'max_tokens': max_tokens, 'usage': {'include': True}, 'reasoning': reasoning,
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    for attempt in range(3):
        try:
            req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            u = r.get('usage') or {}
            cost = u.get('cost') or 0
            if not cost and model in PRICES:
                cost = ((u.get('prompt_tokens') or 0) * PRICES[model][0] + (u.get('completion_tokens') or 0) * PRICES[model][1]) / 1e6
            try:
                return json.loads(text[text.find('{'): text.rfind('}') + 1]), cost
            except json.JSONDecodeError:
                return None, cost
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            time.sleep(2 + 2 * attempt)
        except Exception:  # noqa: BLE001
            time.sleep(2)
    return None, 0


def hypothesis(statement):
    """The statement of a card as a proposition: 'theorem name B : T' becomes '∀ B, T'."""
    i = statement.find('theorem ')
    rest = statement[i + len('theorem '):]
    name = re.match(r'[^\s:({\[⦃]+', rest).group(0)
    rest = rest[len(name):]
    depth = 0
    for j, ch in enumerate(rest):
        if ch in OPEN:
            depth += 1
        elif ch in CLOSE:
            depth -= 1
        elif ch == ':' and depth == 0 and rest[j + 1:j + 2] != '=':
            binders, concl = rest[:j].strip(), rest[j + 1:].strip()
            return (f'∀ {binders}, {concl}' if binders else concl), name
    raise ValueError('no type in statement')


def needs_with_full_statement():
    out = collections.OrderedDict()
    for f in sorted(glob.glob(os.path.join(PACKS, '*.needs.json'))):
        d = json.load(open(f, encoding='utf-8'))
        for n in d['needs']:
            if n['answer'] == 'full statement':
                out[(d['field'], n['need'])] = {'field': d['field'], 'field_name': d['name'], 'need': n['need'], 'text': n['text'],
                                                'precise': (n.get('check_of_the_sentence') or {}).get('precise_statement') or '',
                                                'cards': []}
    for f in sorted(glob.glob(os.path.join(PACKS, '*.jsonl'))):
        if f.endswith('.route.jsonl'):
            continue
        for line in open(f, encoding='utf-8'):
            r = json.loads(line)
            k = (r['field'], r['need'])
            if k in out and r['relation'] == 'full statement' and r['card'] not in [c['card'] for c in out[k]['cards']]:
                out[k]['cards'].append({'card': r['card'], 'theorem': r['theorem']})
    return out


def card_location(card_id):
    _, file, line = card_id.rsplit(':', 2)
    return file, int(line)


def run(args):
    """One step: collect finished compilations, send new attempts to the model and to the compiler, save the state.

    Repeat until it reports that every need is done. The state file holds source text and stays outside the repository
    (GLEANER_BRIDGE_STATE, default ~/bridge_state.json)."""
    import modal
    state_path = os.environ.get('GLEANER_BRIDGE_STATE', os.path.expanduser('~/bridge_state.json'))
    if os.path.exists(state_path):
        st = json.load(open(state_path, encoding='utf-8'))
    else:
        statements = {}
        for line in open(os.environ['GLEANER_STATEMENTS'], encoding='utf-8'):
            r = json.loads(line)
            statements[(r['file'], r['line'])] = r['statement']
        st = {'spent': 0.0, 'needs': {}}
        for k, n in needs_with_full_statement().items():
            cards = []
            for c in n['cards'][:2]:
                file, line = card_location(c['card'])
                if (file, line) in statements:
                    hyp, _ = hypothesis(statements[(file, line)])
                    cards.append({**c, 'file': file, 'line': line, 'statement': statements[(file, line)], 'hyp': hyp})
            st['needs'][f'{k[0]}:{k[1]}'] = {'need': n, 'cards': cards, 'card_index': 0, 'round': 0, 'history': [],
                                            'cost': 0.0, 'result': None, 'call': None}
    # 1. collect
    for key, s in st['needs'].items():
        if s['call']:
            try:
                res = modal.FunctionCall.from_id(s['call']).get(timeout=0)
            except TimeoutError:
                continue
            except Exception as e:  # noqa: BLE001
                res = {'compiles': False, 'errors': [f'compiler call failed: {type(e).__name__}']}
            last = s['history'][-1]
            last.update({'compiles': res['compiles'], 'errors': res.get('errors'), 'axioms': res.get('axioms'),
                         'card_unused': res.get('card_unused')})
            s['call'] = None
            s['round'] += 1
            if res['compiles']:
                s['result'] = 'compiles'
            elif s['round'] >= args.rounds:
                s['card_index'] += 1
                s['round'] = 0
    # 2. new attempts
    todo = [k for k, s in st['needs'].items() if not s['result'] and not s['call'] and s['card_index'] < len(s['cards'])]
    if todo and st['spent'] < args.budget:
        def write(key):
            s = st['needs'][key]
            n, c = s['need'], s['cards'][s['card_index']]
            user = (f"Field: {n['field_name']}\nNeed {n['need']}: {n['text']}\n"
                    + (f"A checked, more precise wording of the need: {n['precise']}\n" if n['precise'] else '')
                    + f"\nTheorem of the proof ({c['theorem']}), as written in its file:\n{c['statement']}\n\n"
                    + f"The hypothesis `card` is:\n{c['hyp']}\n")
            mine = [h for h in s['history'] if h['card'] == c['card']]
            if mine:
                last = mine[-1]
                user += ('\nYour previous attempt:\nstatement: ' + last['statement'] + '\nproof:\n' + last['proof']
                         + '\nLean reported:\n' + '\n'.join(last['errors'] or ['(no error, but the result was not accepted)'])
                         + '\nRevise the proof, or the statement if it misstates the fact.\n')
            ans, cost = ask(WRITER[0], WRITER[1], WRITE_SYSTEM, user)
            return key, ans, cost

        bridge = modal.Function.from_name(os.environ.get('GLEANER_APP', 'gleaner'), 'bridge')
        with concurrent.futures.ThreadPoolExecutor(16) as pool:
            answers = list(pool.map(write, todo))
        for key, ans, cost in answers:
            s = st['needs'][key]
            s['cost'] += cost
            st['spent'] += cost
            c = s['cards'][s['card_index']]
            if not ans or not isinstance(ans.get('statement'), str) or not isinstance(ans.get('proof'), str):
                s['history'].append({'card': c['card'], 'statement': '', 'proof': '', 'note': '', 'compiles': False,
                                     'errors': ['the model gave no usable answer']})
                s['round'] += 1
                if s['round'] >= args.rounds:
                    s['card_index'] += 1
                    s['round'] = 0
                continue
            s['history'].append({'card': c['card'], 'statement': ans['statement'].strip(), 'proof': ans['proof'],
                                 'note': ans.get('note', ''), 'compiles': None, 'errors': None})
            s['call'] = bridge.spawn({'key': key, 'file': c['file'], 'line': c['line'], 'hyp': c['hyp'],
                                      'statement': ans['statement'].strip(), 'proof': ans['proof']}).object_id
    json.dump(st, open(state_path, 'w', encoding='utf-8'), ensure_ascii=False)
    ok = sum(1 for s in st['needs'].values() if s['result'])
    pending = sum(1 for s in st['needs'].values() if s['call'])
    left = sum(1 for s in st['needs'].values() if not s['result'] and not s['call'] and s['card_index'] < len(s['cards']))
    print(f"compiles {ok} of {len(st['needs'])}; compiling {pending}; to try again {left}; spent {st['spent']:.2f} USD", flush=True)
    if pending or (left and st['spent'] < args.budget):
        return
    path = os.path.join(OUT, 'bridge_full_statements.jsonl')
    with open(path, 'w', encoding='utf-8') as fh:
        for key, s in st['needs'].items():
            n = s['need']
            ok = [h for h in s['history'] if h['compiles']]
            best = ok[-1] if ok else (s['history'][-1] if s['history'] else {})
            fh.write(json.dumps({'field': n['field'], 'need': n['need'], 'need_text': n['text'], 'precise_statement': n['precise'],
                                 'cards_tried': sorted({h['card'] for h in s['history']}), 'card': best.get('card'),
                                 'compiles': bool(ok), 'attempts': len(s['history']),
                                 'formal_statement': best.get('statement', ''), 'proof': best.get('proof', '') if ok else '',
                                 'note': best.get('note', ''), 'axioms': best.get('axioms'), 'card_unused': best.get('card_unused'),
                                 'last_errors': [] if ok else (best.get('errors') or [])[:3],
                                 'writer': WRITER[0], 'cost_usd': round(s['cost'], 4)}, ensure_ascii=False) + '\n')
    print('done; wrote', path)


def check(args):
    path = os.path.join(OUT, 'bridge_full_statements.jsonl')
    rows = [json.loads(line) for line in open(path, encoding='utf-8')]

    def judge(r):
        if not r['compiles'] or r.get('judgement'):
            return r
        user = (f"Sentence: {r['need_text']}\n" + (f"A checked, more precise wording: {r['precise_statement']}\n" if r['precise_statement'] else '')
                + f"\nLean statement (binders and type):\n{r['formal_statement']}\n")
        ans, cost = ask(CHECKER[0], CHECKER[1], CHECK_SYSTEM, user, 4000)
        r['judgement'] = ans or {'verdict': 'no answer', 'reason': ''}
        r['judge'] = CHECKER[0]
        r['judge_cost_usd'] = round(cost, 4)
        return r

    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        rows = list(pool.map(judge, rows))
    with open(path, 'w', encoding='utf-8') as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + '\n')


def summary(args):
    rows = [json.loads(line) for line in open(os.path.join(OUT, 'bridge_full_statements.jsonl'), encoding='utf-8')]
    # The bridges were attempted for the needs that had a full statement at the time; count those that still have one.
    needs = csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(PACKS)), 'tags', 'field_needs.csv'), encoding='utf-8'))
    full = {(r['field'], r['need']) for r in needs if r['best_answer'] == 'direct'}
    attempted, rows = len(rows), [r for r in rows if (r['field'], r['need']) in full]
    ok = [r for r in rows if r['compiles']]
    verdict = collections.Counter((r.get('judgement') or {}).get('verdict', 'not judged') for r in ok)
    out = {'what': __doc__.split('\n')[0].replace(' This step calls models.', ''),
           'needs_attempted': attempted, 'needs': len(rows), 'bridge_compiles': len(ok),
           'bridge_compiles_without_card': sum(1 for r in ok if r.get('card_unused')),
           'bridge_compiles_using_card': sum(1 for r in ok if not r.get('card_unused')),
           'no_bridge': len(rows) - len(ok),
           'judgement_of_the_formal_statement': dict(verdict),
           'faithful_and_compiles': verdict.get('faithful', 0),
           'faithful_and_compiles_using_card': sum(1 for r in ok if not r.get('card_unused')
                                                    and (r.get('judgement') or {}).get('verdict') == 'faithful'),
           'cost_usd_writer': round(sum(r['cost_usd'] for r in rows), 4),
           'cost_usd_writer_note': 'The first round of calls reported no cost and was run before the script recorded tokens; '
                                   'its cost is estimated as the number of first attempts times the mean cost of the later '
                                   'attempts, at list price.',
           'cost_usd_writer_first_round_estimated': round(len(rows) * sum(r['cost_usd'] for r in rows)
                                                          / max(1, sum(r['attempts'] - 1 for r in rows)), 4),
           'cost_usd_judge': round(sum(r.get('judge_cost_usd') or 0 for r in rows), 4),
           'writer': WRITER[0], 'judge': CHECKER[0], 'rounds_per_card': 3, 'cards_per_need_at_most': 2}
    json.dump(out, open(os.path.join(OUT, 'bridge_full_statements.json'), 'w', encoding='utf-8'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('command', choices=['run', 'check', 'summary'])
    ap.add_argument('--rounds', type=int, default=3)
    ap.add_argument('--budget', type=float, default=4.0, help='stop sending new attempts after this many US dollars')
    a = ap.parse_args()
    {'run': run, 'check': check, 'summary': summary}[a.command](a)
