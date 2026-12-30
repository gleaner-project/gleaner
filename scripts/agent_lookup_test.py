"""Test whether an AI agent finds a theorem of the proof faster and more often with the catalogue than from the source.

    python scripts/agent_lookup_test.py questions <queries.json>          writes results/agent_lookup_test/questions.json
    python scripts/agent_lookup_test.py run [--seconds 150]               can be repeated
    python scripts/agent_lookup_test.py judge [--seconds 150]             can be repeated
    python scripts/agent_lookup_test.py summary                           writes results/agent_lookup_test/summary.json

Each question describes, in one or two sentences, a theorem drawn at random from the cards, and asks for a theorem of the
proof that states it. The sentences were written by a model that saw the statement with its name hidden, and none of them
is a need of a field, so no page of the catalogue answers a question directly. The same agent answers under two conditions:

    catalogue    llms.txt and the query tools of gleaner_query.py
    source       the Lean source of the consolidated version with two tools, grep and read_lines, and no catalogue

An answer is right when it names the theorem that was drawn or one with the same statement; names are compared by their
last component, so a name with its full namespace counts, and a file that the answer gives has to match. Any other
theorem that an agent names may state the fact as well: `judge` looks the name up among the statements and asks two
stronger models of different vendors, which do not see the condition, whether the theorem states the fact; it counts
when both say that it does, in full or as a special case.

An agent has at most 20 turns; a turn is one reply of the model, with any number of tool calls. The released runs were
first made with at most 8 turns, and the 73 that ended at that limit without an answer (71 of them from the source) were
made again with at most 20.

GLEANER_STATEMENTS and GLEANER_CONDITIONS name the files described in describe_with_conditions.py; they are needed for
`judge`. A name that is not among the standalone statements is looked up in the source through the same tools.
"""
import argparse, collections, concurrent.futures, gzip, json, os, re, sys, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import agent_reading_test as base  # noqa: E402
import referee  # noqa: E402

OUT = os.path.join(ROOT, 'results', 'agent_lookup_test')
MODELS = [('anthropic/claude-haiku-5.5', {'enabled': False}), ('openai/gpt-6-luna', {'effort': 'minimal'})]
CONDITION = {'catalogue': 'tools', 'source': 'repo'}
ASK = ('Which theorem of the proof states the following fact? Give the Lean name of one such theorem and the file it is in. '
       'A theorem that states the fact in a more general form counts too. Fact: ')
PREFIX = 'rh-alpoge-0ca81d6'


def load(name):
    path = os.path.join(OUT, name)
    return [json.loads(line) for line in open(path, encoding='utf-8')] if os.path.exists(path) else []


def last_names(text):
    return {t.strip('.').split('.')[-1] for t in re.findall(r"[A-Za-z_«][\w.'«»₀-ₜ]*", text)}


def names_the_target(q, answer):
    """The answer gives the name of the theorem that was drawn, or of one with the same statement, and no other file."""
    said, with_file = last_names(answer), '.lean' in answer
    return any(name.split('.')[-1] in said and (not with_file or file.split('/')[-1] in answer) for name, file in q['gold'])


def questions(path):
    """queries.json: a list of {"card": id, "same": [ids of cards with the same statement], "text": the sentence}."""
    cards = {c['id']: c for c in base.Catalogue().cards}
    out = []
    for i, q in enumerate(json.load(open(path, encoding='utf-8'))):
        out.append({'id': f'q{i + 1:03d}', 'type': 'find_theorem', 'fact': q['text'], 'question': ASK + q['text'], 'card': q['card'],
                    'gold': sorted([cards[c]['name'], cards[c]['file']] for c in q['same'] if c in cards)})
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, 'questions.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(out), 'questions')


def run(args):
    qs = json.load(open(os.path.join(OUT, 'questions.json'), encoding='utf-8'))
    done = {(r['model'], r['condition'], r['question']) for r in load('runs.jsonl')}
    todo = [(m, e, c, q) for q in qs for m, e in MODELS for c in CONDITION if (m, c, q['id']) not in done]
    cat = base.Catalogue(); cat.index, cat.profiles, cat.facts
    llms = open(os.path.join(ROOT, 'llms.txt'), encoding='utf-8').read()
    lock, start, n = threading.Lock(), time.time(), [0]

    def work(job):
        m, e, c, q = job
        if time.time() - start > args.seconds:
            return
        rec = base.run_one(args, cat, m, e, CONDITION[c], {**q, 'gold': []}, '', llms)  # graded in judge
        if 'error' in rec:
            return
        rec['condition'] = c
        rec.pop('correct')
        with lock, open(os.path.join(OUT, 'runs.jsonl'), 'a', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + '\n'); n[0] += 1
    with concurrent.futures.ThreadPoolExecutor(args.threads) as pool:
        list(pool.map(work, todo))
    print('runs', n[0], 'left', len(todo) - n[0], 'in', round(time.time() - start), 's')


def named(answer, by_name):
    """The theorem an answer names: a path with a line or file in the answer decides between theorems with one name."""
    found = [k for t in re.findall(r"[A-Za-z_«][\w.'«»₀-ₜ]*", answer) for k in by_name.get(t.strip('.').split('.')[-1], [])]
    in_file = [k for k in found if k[0].split('/')[-1] in answer]
    return list(dict.fromkeys(in_file or found))[:4]


def from_source(answer):
    """The text of a theorem that has no card, read from the source."""
    for t in re.findall(r"[A-Za-z_«][\w.'«»₀-ₜ]*", answer):
        name = t.strip('.').split('.')[-1]
        if len(name) < 4 or name in ('lean', 'ANSWER', 'theorem', 'lemma'):
            continue
        r = json.loads(base.repo_tool('grep', {'pattern': rf"(theorem|lemma)\s+([\w.'«»]*\.)?{re.escape(name)}(\s|$)", 'max_results': 10}))
        lines = r.get('lines') or []
        lines = [x for x in lines if x.split(':')[0].split('/')[-1] in answer] or lines
        if lines:
            file, line = lines[0].split(':')[:2]
            return file, int(line), base.repo_tool('read_lines', {'file': file, 'start': max(1, int(line) - 1), 'count': 25})
    return None


def judge(args):
    st, by_name = {}, collections.defaultdict(list)
    for s in map(json.loads, open(os.environ['GLEANER_STATEMENTS'])):
        k = (s['file'], s['line']); st[k] = s['statement']
        by_name[s.get('name', '').split('.')[-1] or re.sub(r'^.*?(?:theorem|lemma)\s+(\S+).*$', r'\1', s['statement'], flags=re.S).split('.')[-1]].append(k)
    given = {r['id']: r['conditions'] for r in map(json.loads, gzip.open(os.environ['GLEANER_CONDITIONS'], 'rt'))}
    qs = {q['id']: q for q in json.load(open(os.path.join(OUT, 'questions.json'), encoding='utf-8'))}
    done = {(r['question'], r['answer']) for r in load('judgements.jsonl')}
    todo = list({(r['question'], r['answer']) for r in load('runs.jsonl') if not r['not_found'] and not names_the_target(qs[r['question']], r['answer'])} - done)
    lock, start, n = threading.Lock(), time.time(), [0]

    def ask(model, effort, need, conditions, statement):
        body = {'model': model, 'max_tokens': 4000, 'usage': {'include': True}, 'reasoning': effort, 'messages': [
            {'role': 'system', 'content': referee.SYSTEM_CONDITIONS},
            {'role': 'user', 'content': f'NEED\n{need}\n\nCONDITIONS DECLARED BEFORE THE THEOREM\n{conditions or "none"}\n\nTHEOREM (Lean 4)\n{statement}\n\n'
                                        'DESCRIPTION OF THE THEOREM (written by a model)\nnone'}]}
        r = base.chat(args, body)
        text = (r or {}).get('choices', [{}])[0].get('message', {}).get('content') or ''
        u = (r or {}).get('usage') or {}
        p = referee.PRICES[model]
        try:
            return json.loads(text[text.find('{'): text.rfind('}') + 1])['relation'], u.get('cost') or (u.get('prompt_tokens', 0) * p[0] + u.get('completion_tokens', 0) * p[1]) / 1e6
        except (ValueError, KeyError):
            return None, 0.0

    def work(job):
        qid, answer = job
        if time.time() - start > args.seconds:
            return
        rec = {'question': qid, 'answer': answer, 'theorem': None, 'relations': {}, 'states_the_fact': False, 'cost_usd': 0.0}
        options = [(f, l, given.get(f'{PREFIX}:{f}:{l}'), st[(f, l)]) for f, l in named(answer, by_name)]
        if not options:
            r = from_source(answer)
            options = [(r[0], r[1], None, r[2])] if r else []
        for f, l, conditions, statement in options:
            rel = {}
            for model, effort in referee.PAIR_OF_MODELS:
                rel[model], usd = ask(model, effort, qs[qid]['fact'], conditions, statement); rec['cost_usd'] += usd
                if rel[model] is None:
                    return
                if rel[model] not in ('direct', 'special_case'):
                    break
            rec.update(theorem=f'{f}:{l}', relations=rel)
            if len(rel) == 2 and set(rel.values()) <= {'direct', 'special_case'}:
                rec['states_the_fact'] = True
                break
        with lock, open(os.path.join(OUT, 'judgements.jsonl'), 'a', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + '\n'); n[0] += 1
    with concurrent.futures.ThreadPoolExecutor(args.threads) as pool:
        list(pool.map(work, todo))
    print('judged', n[0], 'left', len(todo) - n[0])


def interval(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / 2 / n) / d, z * ((p * (1 - p) + z * z / 4 / n) / n) ** 0.5 / d
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]


def summary():
    judged = {(r['question'], r['answer']): r for r in load('judgements.jsonl')}
    rows, runs = [], load('runs.jsonl')
    qs = {q['id']: q for q in json.load(open(os.path.join(OUT, 'questions.json'), encoding='utf-8'))}
    for r in runs:
        r['names_the_target'] = not r['not_found'] and names_the_target(qs[r['question']], r['answer'])
    for m, _ in MODELS:
        for c in CONDITION:
            rs = [r for r in runs if r['model'] == m and r['condition'] == c]
            if not rs:
                continue
            target = sum(r['names_the_target'] for r in rs)
            other = sum((judged.get((r['question'], r['answer'])) or {}).get('states_the_fact', False) for r in rs if not r['names_the_target'] and not r['not_found'])
            nf, n = sum(r['not_found'] for r in rs), len(rs)
            rows.append({'model': m, 'condition': c, 'questions': n, 'correct': target + other, 'names_the_target': target,
                         'names_another_theorem_that_states_the_fact': other, 'answered_not_found': nf, 'wrong': n - target - other - nf,
                         'correct_interval_95': interval(target + other, n),
                         'tool_calls_per_question': round(sum(r['tool_calls'] for r in rs) / n, 2),
                         'input_tokens_per_question': round(sum(r['input_tokens'] for r in rs) / n),
                         'cost_usd_per_question': round(sum(base.cost_of(r) for r in rs) / n, 5)})
    json.dump({'what': __doc__.split('\n')[0], 'judges': [m for m, _ in referee.PAIR_OF_MODELS], 'turns_at_most': 20, 'rows': rows,
               'cost_usd_judges': round(sum(r['cost_usd'] for r in judged.values()), 2)},
              open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    for r in rows:
        print(r)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('command', choices=['questions', 'run', 'judge', 'summary']); ap.add_argument('queries', nargs='?')
    ap.add_argument('--endpoint', default=referee.ENDPOINT); ap.add_argument('--key-env', default='OPENROUTER_API_KEY')
    ap.add_argument('--seconds', type=int, default=150); ap.add_argument('--threads', type=int, default=16); ap.add_argument('--max-turns', type=int, default=20)
    a = ap.parse_args()
    {'questions': lambda: questions(a.queries), 'run': lambda: run(a), 'judge': lambda: judge(a), 'summary': summary}[a.command]()
