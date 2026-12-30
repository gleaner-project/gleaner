"""Describe the standalone theorems again, together with the conditions that are written earlier in their files.

    python scripts/describe_with_conditions.py conditions <src folder> <conditions.jsonl.gz>                      no model
    GLEANER_STATEMENTS=... GLEANER_CONDITIONS=... python scripts/describe_with_conditions.py write <descriptions.jsonl>    can be repeated
    GLEANER_STATEMENTS=... GLEANER_CONDITIONS=... python scripts/describe_with_conditions.py check <descriptions.jsonl> <checks.jsonl>
    python scripts/describe_with_conditions.py apply <descriptions.jsonl> <checks.jsonl>                          no model

A Lean file can declare variables and assumptions once, in `variable` lines, and every later theorem that mentions the
variables takes them along. The lines of the theorem do not show them, so a model that sees only those lines leaves out
conditions such as "p is prime" or "the space is finite-dimensional".

`conditions` reads the source files of the cards and collects, for each theorem, the variables that its statement
mentions, the variables those depend on, the type-class assumptions on them, and the hypotheses that an `include` adds
(audit/section_hypotheses.csv). It follows sections, namespaces and `omit`, and it is a text scan, not an elaboration.

`write` asks a model for the description, with the conditions before the statement. `check` asks a model of another
vendor whether the description is faithful and can be read alone. `apply` writes both into cards.jsonl.gz and the counts
into full_run.json.

GLEANER_STATEMENTS names a file with one JSON object per line (file, line, statement; compile_check_statements.py writes
it). Statements and conditions are source text of a version without a licence; they are sent to the models and are not
published. The key is read from OPENROUTER_API_KEY.
"""
import argparse, collections, concurrent.futures, csv, gzip, json, os, re, threading, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6')
PREFIX = 'rh-alpoge-0ca81d6'
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
WRITER, CHECKER = ('openai/gpt-6.2-sol', {'effort': 'low'}), ('anthropic/claude-haiku-5.5', {'effort': 'low'})
# List prices per million input and output tokens, used when a call reports no cost.
PRICES = {'openai/gpt-6.2-sol': (2.0, 10.0)}

WRITE = '''The user message is the statement of a Lean 4 theorem that uses only the Mathlib library. Lines before the statement declare variables and assumptions that the file introduces earlier; they are part of the theorem. Write a plain-language description of what the theorem states, as a mathematician would state it in a paper: one or two English sentences giving the hypotheses and the conclusion. Include every assumption on the objects that changes the mathematics (for example that p is prime, that a space is finite-dimensional or complete, that a norm is ultrametric, that a ring is a domain); leave out assumptions that only make sense in Lean, such as decidable equality. Say what kind of object each letter is. Use ordinary mathematical words and, where natural, simple inline formulas; do not use Lean identifiers, do not mention Lean, the theorem's name, type classes or coercions. If the meaning of an object is not clear, describe it by its type. Do not add facts that the statement does not contain. Keep it to at most two sentences and about 70 words, in plain text without dollar signs. Answer with the description only.'''

CHECK = '''You check a short description of a Lean 4 theorem built on Mathlib. You get the conditions that the file declares before the theorem (they are part of the theorem), the statement, and the description.
Answer with JSON only: {"faithful": true or false, "self_contained": true or false, "problem": "<at most 25 words, or empty>"}.
faithful: the description states what the theorem states, with no wrong or invented content. Leaving out technical side conditions is acceptable when the described result stays true and means the same; a missing hypothesis that makes the description false or stronger than the theorem, a wrong hypothesis, conclusion or object is not acceptable.
self_contained: a mathematician who has never seen this library could understand the description; standard mathematics needs no explanation.'''

CLOSE = {'(': ')', '{': '}', '[': ']', '⦃': '⦄'}
NAME = re.compile(r"[^\W\d][\w'₀-ₜ]*", re.U)
HEAD = re.compile(r"^\s*[\w']+\s*:")


def groups(text):
    """The bracketed groups of a line, as (opening bracket, content)."""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch in CLOSE:
            if depth == 0:
                start = i
            depth += 1
        elif ch in CLOSE.values() and depth:
            depth -= 1
            if depth == 0:
                out.append((text[start], text[start + 1:i]))
    return out


def without_comments(text):
    text = re.sub(r'/-.*?-/', lambda m: '\n' * m[0].count('\n'), text, flags=re.S)
    return re.sub(r'--.*', '', text)


def scan(text, wanted, included):
    """For each wanted line of a file: the conditions declared before it that its statement uses, as Lean binders."""
    lines, frames, out, i = without_comments(text).split('\n'), [[]], {}, 0
    while i < len(lines):
        s = lines[i].strip()
        if i + 1 in wanted:
            statement, j = '', i
            while j < len(lines) and j < i + 60:
                statement += ' ' + lines[j]
                if ':=' in lines[j]:
                    break
                j += 1
            statement = statement.split(':=')[0]
            omitted, extra, k = [], [], i - 1
            while k >= 0 and (re.match(r'\s*(omit|open|include|set_option|@\[)', lines[k]) or re.match(r'\s*variable\b.*\bin\s*$', lines[k])
                              or not lines[k].strip() and k > i - 2):
                if lines[k].strip().startswith('omit'):
                    omitted += [x.strip() for _, x in groups(lines[k])]
                if lines[k].strip().startswith('variable'):
                    extra += groups(lines[k])
                k -= 1
            declared = [b for f in frames for b in f] + extra
            own = {n for b, x in groups(statement) if ':' in x and b != '[' for n in NAME.findall(x.split(':')[0])}
            types = {}
            for b, x in declared:
                if b != '[' and ':' in x:
                    names, t = x.split(':', 1)
                    types.update({n: t.strip() for n in NAME.findall(names)})
            used = {n for n in NAME.findall(statement) if n in types and n not in own} | {n for n in included.get(wanted[i + 1], []) if n in types}
            grew = True
            while grew:
                more = {w for n in used for w in NAME.findall(types[n]) if w in types} - used
                used |= more; grew = bool(more)
            text_of = []
            for b, x in declared:
                if b == '[':
                    body = x.split(':', 1)[1] if HEAD.match(x) else x
                    about = {w for w in NAME.findall(body) if w in types}
                    if about and about <= used and x.strip() not in omitted:
                        text_of.append('[' + ' '.join(body.split()) + ']')
                elif ':' in x:
                    names, t = x.split(':', 1)
                    keep = [n for n in NAME.findall(names) if n in used and types[n] == t.strip()]
                    if keep:
                        text_of.append(b + ' '.join(keep) + ' : ' + ' '.join(t.split()) + CLOSE[b])
            if text_of:
                out[wanted[i + 1]] = ' '.join(dict.fromkeys(text_of))
        if re.match(r'(noncomputable\s+)?section\b', s) or re.match(r'namespace\b', s):
            frames.append([])
        elif re.match(r'end\b', s):
            if len(frames) > 1:
                frames.pop()
        elif re.match(r'variable\b', s):
            t, k = s[8:], i
            open_ = sum(t.count(x) for x in CLOSE) - sum(t.count(x) for x in CLOSE.values())
            while (open_ > 0 or (k + 1 < len(lines) and re.match(r'\s+[\(\[\{⦃]', lines[k + 1]))) and k + 1 < len(lines):
                k += 1; t += ' ' + lines[k]
                open_ += sum(lines[k].count(x) for x in CLOSE) - sum(lines[k].count(x) for x in CLOSE.values())
            if not re.search(r'\bin\s*$', t):
                frames[-1] += groups(t)
        i += 1
    return out


def cards():
    with gzip.open(os.path.join(BASE, 'cards.jsonl.gz'), 'rt') as fh:
        return [json.loads(line) for line in fh]


def conditions(src, out):
    included = {r['id']: r['included'].split() for r in csv.DictReader(open(os.path.join(BASE, 'audit', 'section_hypotheses.csv')))}
    by_file = collections.defaultdict(dict)
    for c in cards():
        by_file[c['file']][c['line_start']] = c['id']
    found = {}
    for name, wanted in by_file.items():
        found.update(scan(open(os.path.join(src, name), encoding='utf-8').read(), wanted, included))
    with gzip.open(out, 'wt') as fh:
        for i in sorted(found):
            fh.write(json.dumps({'id': i, 'conditions': found[i]}, ensure_ascii=False) + '\n')
    print('cards', sum(map(len, by_file.values())), '| cards that use a condition written earlier', len(found))


def ask(model, effort, system, user):
    body = {'model': model, 'max_tokens': 4000, 'usage': {'include': True}, 'reasoning': effort,
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    for attempt in range(4):
        try:
            req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=110).read())
            text, u = (r['choices'][0]['message'].get('content') or '').strip(), r.get('usage') or {}
            if text:
                p = PRICES.get(model, (0, 0))
                return text, u.get('cost') or (u.get('prompt_tokens', 0) * p[0] + u.get('completion_tokens', 0) * p[1]) / 1e6
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 402, 403, 404):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            time.sleep(2 + 3 * attempt)
        except Exception:  # noqa: BLE001
            time.sleep(1 + attempt)
    return None


def run(mode, descriptions, checks, seconds, budget, threads):
    given = {r['id']: r['conditions'] for r in map(json.loads, gzip.open(os.environ['GLEANER_CONDITIONS'], 'rt'))}
    statement = {}
    for r in map(json.loads, open(os.environ['GLEANER_STATEMENTS'])):
        statement[f"{PREFIX}:{r['file']}:{r['line']}"] = r['statement']
    written = {r['id']: r['description'] for r in map(json.loads, open(descriptions))} if os.path.exists(descriptions) else {}
    out = descriptions if mode == 'write' else checks
    done = {r['id'] for r in map(json.loads, open(out))} if os.path.exists(out) else set()
    ids = [c['id'] for c in cards()] if mode == 'write' else list(written)
    (model, effort), system = (WRITER, WRITE) if mode == 'write' else (CHECKER, CHECK)
    lock, start, spent, n = threading.Lock(), time.time(), [0.0], [0]

    def work(i):
        if time.time() - start > seconds or spent[0] > budget:
            return
        user = (given.get(i, '') + '\n\n' + statement[i]).strip() if mode == 'write' else \
            f"CONDITIONS\n{given.get(i) or 'none'}\n\nSTATEMENT\n{statement[i]}\n\nDESCRIPTION\n{written[i]}"
        r = ask(model, effort, system, user)
        if not r:
            return
        rec = {'id': i, 'model': model, 'cost': r[1]}
        if mode == 'write':
            rec['description'] = ' '.join(r[0].split())
        else:
            try:
                rec['check'] = json.loads(r[0][r[0].find('{'): r[0].rfind('}') + 1])
            except ValueError:
                return
        with lock, open(out, 'a', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + '\n'); spent[0] += r[1]; n[0] += 1
    todo = [i for i in ids if i not in done]
    with concurrent.futures.ThreadPoolExecutor(threads) as pool:
        list(pool.map(work, todo))
    print(mode, 'done', n[0], 'left', len(todo) - n[0], 'cost', round(spent[0], 2))


def apply(descriptions, checks):
    new = {r['id']: r for r in map(json.loads, open(descriptions))}
    checked = {r['id']: r for r in map(json.loads, open(checks))}
    total, tagged = collections.Counter(), collections.Counter()
    rows = cards()
    for c in rows:
        if c['id'] in new:
            c['gloss'], c['gloss_model'] = new[c['id']]['description'], new[c['id']]['model']
            c.pop('gloss_check', None)
        if c['id'] in checked:
            k = checked[c['id']]
            c['gloss_check'] = {'faithful': bool(k['check'].get('faithful')), 'self_contained': bool(k['check'].get('self_contained')),
                                'problem': str(k['check'].get('problem') or ''), 'model': k['model']}
        g = c.get('gloss_check')
        for count, applies in ((total, True), (tagged, bool(c.get('use')))):
            if applies and count is tagged:
                count['with a use tag'] += 1
            if applies and g:
                count['checked'] += 1; count['faithful'] += g['faithful']; count['self-contained'] += g['self_contained']
                count['both'] += g['faithful'] and g['self_contained']
    with gzip.open(os.path.join(BASE, 'cards.jsonl.gz'), 'wt') as fh:
        for c in rows:
            fh.write(json.dumps(c, ensure_ascii=False) + '\n')
    path = os.path.join(BASE, 'full_run.json')
    summary = json.load(open(path))
    summary['cards_description_check'], summary['cards_with_use_tag_description_check'] = dict(total), dict(tagged)
    summary['description_models'] = {'cards': {'written_by': sorted({r['model'] for r in new.values()}), 'checked_by': sorted({r['model'] for r in checked.values()})},
                                     'concepts': {'written_by': ['anthropic/claude-haiku-5.5'], 'checked_by': ['openai/gpt-6-luna']}}
    summary.pop('description_check_model', None)
    json.dump(summary, open(path, 'w'), indent=1, ensure_ascii=False)
    print(len(new), 'descriptions,', len(checked), 'checks;', dict(total))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('command', choices=['conditions', 'write', 'check', 'apply']); ap.add_argument('paths', nargs='+')
    ap.add_argument('--seconds', type=float, default=150); ap.add_argument('--budget', type=float, default=150, help='US dollars for this call')
    ap.add_argument('--threads', type=int, default=32)
    a = ap.parse_args()
    if a.command == 'conditions':
        conditions(*a.paths)
    elif a.command == 'apply':
        apply(*a.paths)
    else:
        run(a.command, a.paths[0], a.paths[-1], a.seconds, a.budget, a.threads)
