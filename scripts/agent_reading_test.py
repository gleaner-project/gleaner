"""Test whether an AI agent can get what it needs from the paper and from the entry files.

Questions have known answers: number questions (the answer is a fact of results/facts.json) and
lookup questions (the answer is on a card). Each question is asked under three conditions:

    paper        the agent gets the text of the paper and nothing else
    paper+tools  the paper, llms.txt and the five query tools of gleaner_query.py
    tools        llms.txt and the query tools, without the paper
    repo         the Lean source of the consolidated version and two tools, grep and read_lines, without the
                 catalogue (a baseline: an agent working on the raw repository). The tools run on Modal, in the
                 image of run_on_modal.py, which holds the source; only the lookup questions that the source can
                 answer are asked (find_theorem and card_location)

For every run the script records whether the answer is right, the number of tool calls, the tokens and
the cost. This step calls models (through an OpenAI-compatible endpoint); everything else is plain code.

Usage:
    python scripts/agent_reading_test.py questions                      writes results/agent_test/questions.json
    python scripts/agent_reading_test.py run --paper paper.txt [--seconds 150] [--models M1 M2]
    python scripts/agent_reading_test.py summary                        writes results/agent_test/summary.json

`run` can be repeated: it skips runs that are already in results/agent_test/runs.jsonl.
"""
import argparse
import collections
import concurrent.futures
import json
import os
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from gleaner_query import Catalogue  # noqa: E402

OUT = os.path.join(ROOT, 'results', 'agent_test')
SYSTEM = ("You answer questions about the Gleaner case study on the Lean 4 proof of the Riemann Hypothesis. "
          "Use only the material and the tools you are given; do not answer from memory. "
          "Finish with one line of the form 'ANSWER: <answer>'. For a number, give the number. "
          "If the material does not let you answer, write 'ANSWER: NOT FOUND'.")
NUMBER_QUESTIONS = [
    ('first_release.declarations', 'How many declarations (definitions and theorems) does the first release of the proof contain?'),
    ('first_release.theorems', 'How many theorems does the first release of the proof contain?'),
    ('first_release.dependencies', 'How many dependencies between declarations does the first release have?'),
    ('standalone_theorem_share', 'What percentage of the theorems of the first release are standalone, meaning that their statement needs only the base library?'),
    ('standalone_or_base_concepts_share', 'What percentage of the theorems are standalone or need only concepts defined directly from the base library?'),
    ('statement_set_at_most_10_share', 'What percentage of the theorems have a statement set of at most 10 declarations?'),
    ('standalone_proof_set_empty_share', 'Among the standalone theorems of the first release, what percentage have an empty proof set?'),
    ('proof_cites_at_most_3_share', 'For what percentage of the theorems does the proof cite at most 3 theorems of the proof directly?'),
    ('concepts', 'How many concepts does the proof introduce?'),
    ('concepts_built_from_base_library', 'How many of the concepts are defined directly from the base library?'),
    ('concepts_needed_by_100_or_more', 'How many concepts are needed by 100 or more declarations?'),
    ('top_1000_concepts_coverage_share', 'What percentage of the grouped declarations do the 1,000 most needed concepts cover?'),
    ('top_5000_concepts_coverage_share', 'What percentage of the grouped declarations do the 5,000 most needed concepts cover?'),
    ('groups', 'How many groups of declarations with the same statement set are there?'),
    ('grouped_declarations', 'How many declarations belong to a group?'),
    ('standalone_theorems_with_base_only_proof', 'For how many standalone theorems do both the statement and the reference proof need only the base library?'),
    ('cards', 'How many cards (standalone theorem statements of the consolidated version) does the catalogue hold?'),
    ('cards_with_use_tag', 'How many cards carry at least one use tag of an applied field?'),
    ('consolidated.statements_checked', 'How many theorem statements of the consolidated version did the compile check examine?'),
    ('fields', 'How many applied fields have a page of results?'),
    ('field_needs', 'How many needs do the field profiles contain in total?'),
    ('field_needs_matched_share#numerator', 'For how many needs of the field profiles is there a matching theorem (full statement, special case or lemma) that both judging models accept?'),
    ('field.cryptography.statement_level', 'How many needs of the cryptography profile are answered by a full statement or a special case?'),
    ('search.target_top_ten_share', 'For what percentage of plain-language queries is the target within the first ten results of the default search?'),
    ('descriptions.cost_usd', 'What did it cost, in US dollars, to write the descriptions of the cards?'),
]
REPO_SYSTEM = ("\n\nYou have the Lean 4 source of the consolidated version of the proof (repository "
               "leanprover-community/riemann-hypothesis, commit 0ca81d6, folder src: 58,947 files, about 13.7 million lines) "
               "and two tools to search and read it. There is no catalogue.")
REPO_TOOLS = [
    ('grep', 'Search the .lean files of the source with a regular expression (grep -E). Returns lines as path:line:text, '
             'at most 5 per file.', {'pattern': 'string', 'max_results': 'integer'}, ['pattern']),
    ('read_lines', 'Read lines of one source file, given its path relative to src as grep shows it.',
     {'file': 'string', 'start': 'integer', 'count': 'integer'}, ['file']),
]
_repo_fn = None


def repo_tool(name, args):
    global _repo_fn
    import modal
    if _repo_fn is None:
        _repo_fn = modal.Function.from_name(os.environ.get('GLEANER_APP', 'gleaner'), 'source_tool')
    try:
        out = _repo_fn.remote('grep' if name == 'grep' else 'read', args)
    except Exception as e:  # noqa: BLE001
        out = {'error': f'{type(e).__name__}: {e}'}
    text = json.dumps(out, ensure_ascii=False)
    return text if len(text) <= 8000 else text[:8000] + ' ... [cut]'


TOOLS = [
    ('get_fact', 'A headline number of the case study with its unit, definition and source file. Pass a fact id or words; without an argument, the list of fact ids.',
     {'id_or_words': 'string'}, []),
    ('search_cards', 'Find theorems of the proof by plain mathematical words. Returns cards with Lean name, description, link and, where present, overlap check and use tags.',
     {'query': 'string', 'k': 'integer'}, ['query']),
    ('get_card', 'The whole card of a theorem, by its Lean name or its card id.', {'name_or_id': 'string'}, ['name_or_id']),
    ('list_fields', 'The applied fields that have a page of results.', {}, []),
    ('get_field', 'The needs of a field and the theorems that answer them. Pass a need identifier to get every theorem for that need.',
     {'field': 'string', 'need': 'string'}, ['field']),
]


def tool_specs(tools=None):
    return [{'type': 'function', 'function': {'name': n, 'description': d, 'parameters': {
        'type': 'object', 'properties': {k: {'type': t} for k, t in props.items()}, 'required': req}}}
        for n, d, props, req in (tools or TOOLS)]


def call_tool(cat, name, args):
    try:
        if name == 'get_fact':
            out = cat.fact(args.get('id_or_words') or None)
        elif name == 'search_cards':
            out = cat.find(args['query'], k=min(max(int(args.get('k') or 5), 1), 10))
        elif name == 'get_card':
            out = cat.card(args['name_or_id'])
        elif name == 'list_fields':
            out = cat.fields()
        elif name == 'get_field':
            out = cat.field(args['field'], args.get('need') or None)
        else:
            out = {'error': 'unknown tool'}
    except Exception as e:  # noqa: BLE001
        out = {'error': f'{type(e).__name__}: {e}'}
    text = json.dumps(out, ensure_ascii=False)
    return text if len(text) <= 8000 else text[:8000] + ' ... [cut; ask for one need or a smaller k]'


def make_questions(cat, seed=20261208):
    rng = random.Random(seed)
    facts = {f['id']: f for f in cat.facts}
    qs = []
    for fid, text in NUMBER_QUESTIONS:
        key, _, part = fid.partition('#')
        qs.append({'id': f'n{len(qs) + 1:02d}', 'type': 'number', 'question': text, 'gold': facts[key][part or 'value'], 'fact': fid})
    cat.profiles  # builds the need index
    strict = lambda u: u['level'] == 1 and set(u['sources'].values()) <= {'direct', 'special_case'}
    loose = lambda u: bool(set(u['sources'].values()) & {'direct', 'special_case'})
    needs = collections.defaultdict(lambda: {'strict': set(), 'loose': set(), 'direct': False})
    for (field, need), rows in cat._by_need.items():
        for c, u in rows:
            if strict(u):
                needs[(field, need)]['strict'].add(c['name'])
                needs[(field, need)]['direct'] |= set(u['sources'].values()) == {'direct'}
            if loose(u):
                needs[(field, need)]['loose'].add(c['name'])
    ready = sorted(k for k, v in needs.items() if v['strict'])
    rng.shuffle(ready)
    ready.sort(key=lambda k: not needs[k]['direct'])       # needs with a full statement first
    picked, seen = [], collections.Counter()
    for k in ready:
        if seen[k[0]] < 2 and len(picked) < 15:
            picked.append(k); seen[k[0]] += 1
    text_of = {(f, n['id']): n['need'] for f, p in cat.profiles.items() for n in p['needs']}
    for k in picked:
        qs.append({'id': f'f{len(qs) + 1:02d}', 'type': 'find_theorem',
                   'question': 'Does the catalogue contain a theorem that states the following fact or a special case of it? If so, '
                               'give the Lean name of one such theorem. Fact: ' + text_of[k],
                   'gold': sorted(needs[k]['loose']), 'need': f'{k[0]}:{k[1]}'})
    tagged = sorted(((c['name'], c) for c in cat.cards if any(strict(u) for u in c.get('use') or [])), key=lambda r: (r[0], r[1]['id']))
    names = collections.Counter(c['name'] for c in cat.cards)
    tagged = [(n, c) for n, c in tagged if names[n] == 1]
    rng.shuffle(tagged)
    for n, c in tagged[:5]:
        qs.append({'id': f'c{len(qs) + 1:02d}', 'type': 'card_location',
                   'question': f'In which file and at which line of the consolidated version is the theorem `{n}` declared?',
                   'gold': {'file': c['file'].split('/')[-1], 'line': c['line_start']}})
    for n, c in tagged[5:10]:
        qs.append({'id': f'u{len(qs) + 1:02d}', 'type': 'theorem_use',
                   'question': f'According to the catalogue, which need of which applied field does the theorem `{n}` answer? '
                               'Give the field and the identifier of the need.',
                   'gold': sorted({f"{u['field']}:{u['need']}" for u in c['use']})})
    return qs


def correct(q, answer):
    a = answer.strip()
    if q['type'] == 'number':
        gold = float(q['gold'])
        nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', a.replace(',', ''))]
        return any(abs(x - gold) <= 0.051 for x in nums)
    if q['type'] == 'find_theorem':
        # names are compared by their last component, so that a name with its full namespace counts
        said = {t.strip('.').split('.')[-1] for t in re.findall(r"[A-Za-z_«][\w.'«»₀-ₜ]*", a)}
        return any(g.split('.')[-1] in said for g in q['gold'])
    if q['type'] == 'card_location':
        return q['gold']['file'].lower() in a.lower() and re.search(rf'\b{q["gold"]["line"]}\b', a) is not None
    low = a.lower().replace('-', ' ')
    return any(g.split(':')[0].replace('-', ' ') in low and re.search(rf'\b{re.escape(g.split(":")[1].lower())}\b', low)
               for g in q['gold'])


def chat(args, body):
    for attempt in range(4):
        try:
            req = urllib.request.Request(args.endpoint, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ[args.key_env], 'Content-Type': 'application/json'})
            return json.loads(urllib.request.urlopen(req, timeout=90).read())
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            time.sleep(2 + 3 * attempt)
        except Exception:  # noqa: BLE001
            time.sleep(2)
    return None


def run_one(args, cat, model, reasoning, cond, q, paper, llms):
    system = SYSTEM
    if cond == 'repo':
        system += REPO_SYSTEM
    elif cond != 'paper':
        system += '\n\nThe repository describes itself to agents in this file (llms.txt):\n\n' + llms
    user = ('PAPER:\n' + paper + '\n\n' if cond not in ('tools', 'repo') else '') + 'QUESTION: ' + q['question']
    messages = [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]
    rec = {'model': model, 'condition': cond, 'question': q['id'], 'type': q['type'], 'tool_calls': 0, 'turns': 0,
           'input_tokens': 0, 'output_tokens': 0, 'cost_usd': 0.0, 'tools': []}
    answer = ''
    for _ in range(args.max_turns):
        body = {'model': model, 'temperature': 0, 'max_tokens': 800, 'usage': {'include': True}, 'messages': messages}
        if reasoning:
            body['reasoning'] = reasoning
        if cond == 'repo':
            body['tools'] = tool_specs(REPO_TOOLS)
        elif cond != 'paper':
            body['tools'] = tool_specs()
        r = chat(args, body)
        if not r or not r.get('choices'):
            rec['error'] = 'no reply'
            break
        u = r.get('usage') or {}
        rec['turns'] += 1
        rec['input_tokens'] += u.get('prompt_tokens') or 0
        rec['output_tokens'] += u.get('completion_tokens') or 0
        rec['cost_usd'] += u.get('cost') or 0
        m = r['choices'][0]['message']
        calls = m.get('tool_calls') or []
        if not calls:
            answer = m.get('content') or ''
            break
        messages.append({'role': 'assistant', 'content': m.get('content'), 'tool_calls': calls})
        for c in calls:
            try:
                a = json.loads(c['function'].get('arguments') or '{}')
            except json.JSONDecodeError:
                a = {}
            rec['tool_calls'] += 1
            rec['tools'].append(c['function']['name'])
            content = repo_tool(c['function']['name'], a) if cond == 'repo' else call_tool(cat, c['function']['name'], a)
            messages.append({'role': 'tool', 'tool_call_id': c['id'], 'content': content})
    lines = [ln for ln in answer.splitlines() if 'ANSWER:' in ln]
    rec['answer'] = (lines[-1].split('ANSWER:', 1)[1] if lines else answer[-300:]).strip()[:400]
    rec['correct'] = bool(lines) and 'NOT FOUND' not in rec['answer'] and correct(q, rec['answer'])
    rec['not_found'] = 'NOT FOUND' in rec['answer']
    return rec


PRICES = {'anthropic/claude-haiku-5.5': (0.1, 0.5), 'openai/gpt-6-luna': (0.1, 0.5)}


def cost_of(r):
    """The cost a call reported, or, when it reported none (calls routed through the account's own provider key), the
    list price of its tokens (OpenRouter, December 2026, US dollars per million input and output tokens)."""
    if r['cost_usd'] or r['model'] not in PRICES:
        return r['cost_usd']
    p_in, p_out = PRICES[r['model']]
    return (r['input_tokens'] * p_in + r['output_tokens'] * p_out) / 1e6


def summarise(runs, questions):
    kind = {q['id']: ('number' if q['type'] == 'number' else 'lookup') for q in questions}
    by_id = {q['id']: q for q in questions}
    for r in runs:
        if by_id[r['question']]['type'] == 'find_theorem':  # graded again from the recorded answer
            r['correct'] = not r['not_found'] and correct(by_id[r['question']], r['answer'])
    answerable = {q['id'] for q in questions if q['type'] in ('find_theorem', 'card_location')}
    out = []
    groups = collections.defaultdict(list)
    for r in runs:
        groups[(r['model'], r['condition'], kind[r['question']])].append(r)
    for (model, cond, k), rows in sorted(groups.items()):
        n = len(rows)
        out.append({'model': model, 'condition': cond, 'questions': k, 'runs': n,
                    'correct': sum(r['correct'] for r in rows), 'answered_not_found': sum(r['not_found'] for r in rows),
                    'wrong': sum((not r['correct']) and (not r['not_found']) for r in rows),
                    'tool_calls_per_question': round(sum(r['tool_calls'] for r in rows) / n, 2),
                    'input_tokens_per_question': round(sum(r['input_tokens'] for r in rows) / n),
                    'output_tokens_per_question': round(sum(r['output_tokens'] for r in rows) / n),
                    'cost_usd': round(sum(cost_of(r) for r in rows), 4)})
    # The lookup questions that the source alone can answer, for every condition, so that the repo baseline can be compared
    for (model, cond, k), rows in sorted(groups.items()):
        rows = [r for r in rows if r['question'] in answerable]
        if k != 'lookup' or not rows:
            continue
        n = len(rows)
        out.append({'model': model, 'condition': cond, 'questions': 'lookup_answerable_from_source', 'runs': n,
                    'correct': sum(r['correct'] for r in rows), 'answered_not_found': sum(r['not_found'] for r in rows),
                    'wrong': sum((not r['correct']) and (not r['not_found']) for r in rows),
                    'tool_calls_per_question': round(sum(r['tool_calls'] for r in rows) / n, 2),
                    'input_tokens_per_question': round(sum(r['input_tokens'] for r in rows) / n),
                    'output_tokens_per_question': round(sum(r['output_tokens'] for r in rows) / n),
                    'cost_usd': round(sum(cost_of(r) for r in rows), 4)})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('command', choices=['questions', 'run', 'summary'])
    ap.add_argument('--paper')
    ap.add_argument('--models', nargs='+', default=['anthropic/claude-haiku-5.5', 'openai/gpt-6-luna'])
    ap.add_argument('--reasoning', nargs='+', default=['{"enabled": false}', '{"effort": "minimal"}'])
    ap.add_argument('--conditions', nargs='+', default=['paper', 'paper+tools', 'tools'])
    ap.add_argument('--endpoint', default='https://openrouter.ai/api/v1/chat/completions')
    ap.add_argument('--key-env', default='OPENROUTER_API_KEY')
    ap.add_argument('--seconds', type=int, default=150)
    ap.add_argument('--threads', type=int, default=12)
    ap.add_argument('--max-turns', type=int, default=8)
    ap.add_argument('--types', nargs='+', help='only questions of these types, for example find_theorem card_location')
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    qpath, rpath = os.path.join(OUT, 'questions.json'), os.path.join(OUT, 'runs.jsonl')
    cat = Catalogue()
    if args.command == 'questions':
        qs = make_questions(cat)
        json.dump(qs, open(qpath, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        print(len(qs), 'questions:', dict(collections.Counter(q['type'] for q in qs)))
        return
    questions = json.load(open(qpath, encoding='utf-8'))
    runs = [json.loads(line) for line in open(rpath, encoding='utf-8')] if os.path.exists(rpath) else []
    if args.command == 'summary':
        s = summarise(runs, questions)
        json.dump({'questions': len(questions), 'runs': len(runs), 'cost_usd': round(sum(cost_of(r) for r in runs), 4), 'rows': s},
                  open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8'), indent=1)
        for row in s:
            print(row)
        print('runs', len(runs), 'cost', round(sum(r['cost_usd'] for r in runs), 4))
        return
    if args.types:
        questions = [q for q in questions if q['type'] in args.types]
    paper = open(args.paper, encoding='utf-8').read() if args.paper else ''
    llms = open(os.path.join(ROOT, 'llms.txt'), encoding='utf-8').read()
    cat.index, cat.profiles, cat.facts  # load before the threads start
    done = {(r['model'], r['condition'], r['question']) for r in runs if 'error' not in r}
    todo = [(m, json.loads(rs), c, q) for m, rs in zip(args.models, args.reasoning) for c in args.conditions for q in questions
            if (m, c, q['id']) not in done]
    print('to run:', len(todo))
    lock, start = threading.Lock(), time.time()

    def work(item):
        if time.time() - start > args.seconds:
            return
        m, rs, c, q = item
        rec = run_one(args, cat, m, rs, c, q, paper, llms)
        if 'error' not in rec:
            with lock, open(rpath, 'a', encoding='utf-8') as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + '\n')

    with concurrent.futures.ThreadPoolExecutor(args.threads) as pool:
        list(pool.map(work, todo))
    print('finished in', round(time.time() - start), 's')


if __name__ == '__main__':
    main()
