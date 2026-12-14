"""Plain-language descriptions for every kind of unit (step 3, describe).

A unit is a declaration (a theorem or a definition) or a group. The request depends on the unit:
  standalone theorem      the statement alone
  any other declaration   the declaration, followed by the text of its anchors as CONTEXT
                          (no CONTEXT when the statement set is too large to be listed)
  group                   a description of each anchor, the number of members, the names of up to
                          20 members and the statements of up to 8
An optional check asks a second model, which sees the full text, whether a description is
faithful and whether it can be read without the artifact.

Commands:
    python describe.py units <declarations> <entries.csv> <groups.csv> <out.jsonl>
                             [--members FILE] [--only FILE] [--groups FILE]
        Build the units from the tables of carry_cost_from_graph.py. The declarations table
        needs the columns `type` (statement text) and `body` (text of a definition).
        --only and --groups are files with one declaration name or one group id per line.
        The anchors of every chosen unit are added, because their descriptions are needed.
    python describe.py write <units.jsonl> <out.jsonl> [--model M] [--seconds N]
    python describe.py check <units.jsonl> <descriptions.jsonl> <out.jsonl> [--model M] [--seconds N]

`write` and `check` can be run again until nothing is left. They call an OpenAI-compatible
chat endpoint (default: OpenRouter) with the key in the environment variable named by --key-env.
"""
import argparse
import concurrent.futures
import json
import os
import time
import urllib.error
import urllib.request

STANDALONE = (
    'The user message is the statement of a Lean 4 theorem that uses only the Mathlib library. '
    'Write a plain-language description of what the theorem states, as a mathematician would state it in a paper: '
    'one or two English sentences giving the hypotheses and the conclusion. Use ordinary mathematical words and, '
    'where natural, simple inline formulas; do not use Lean identifiers, do not mention Lean, the theorem\'s name, '
    'type classes or coercions. If the meaning of an object is not clear, describe it by its type. Do not add facts '
    'that the statement does not contain. Keep it to at most two sentences and about 60 words, in plain text without '
    'dollar signs. Answer with the description only.')
DECLARATION = (
    'The user message gives one declaration from a Lean 4 library built on Mathlib: a theorem statement or a '
    'definition. It may be followed by CONTEXT: other declarations of the same library that the declaration depends '
    'on, each given by its text or by a plain-language description.\n'
    'Write a plain-language description of the declaration, as a mathematician would state it in a paper: one or two '
    'English sentences. For a theorem, give the hypotheses and the conclusion. For a definition, say what object is '
    'defined and how.\n'
    'The description must be readable by someone who has never seen this library. Where the declaration uses a notion '
    'that is not standard mathematics, say in a few words what that notion is; its name may appear once, in backticks, '
    'next to the explanation. If you cannot tell what such a notion is, say that it is a notion of the library and give '
    'its name in backticks.\n'
    'Use ordinary mathematical words and, where natural, simple inline formulas; do not mention Lean, type classes or '
    'coercions. Do not add facts that the declaration does not contain. If the meaning of an object is not clear, '
    'describe it by its type. Keep it to at most two sentences and about 70 words, in plain text without dollar signs. '
    'Answer with the description only.')
GROUP = (
    'The user message describes a group of declarations from a Lean 4 library built on Mathlib. Every member of the group '
    'is stated in terms of the same notions of that library, the ANCHORS. You get a description of each anchor, the number '
    'of members, and some of the members.\n'
    'Write one or two English sentences that tell a reader what this group offers: what the anchors are, in a few words, '
    'and what kind of facts the members establish about them. The text must be readable by someone who has never seen '
    'this library. Do not list member names; an anchor name may appear once, in backticks. Do not add facts that are not '
    'in the input. Keep it to about 60 words, in plain text without dollar signs. Answer with the description only.')
CHECK_DECLARATION = (
    'You check a plain-language description of a declaration from a Lean 4 library built on Mathlib. You get the '
    'declaration, the full text of the library notions it depends on, and the description.\n'
    'Answer with JSON only: {"faithful": true or false, "self_contained": true or false, "problem": "<at most 20 '
    'words, or empty>"}.\n'
    'faithful: the description states what the declaration states, with no wrong or invented content. Leaving out '
    'technical side conditions is acceptable; a wrong hypothesis, conclusion or object is not.\n'
    'self_contained: a mathematician who has never seen this library could understand the description; every notion '
    'that is not standard mathematics is explained in the description itself, not only named.')
CHECK_GROUP = (
    'You check a short description of a group of declarations from a Lean 4 library built on Mathlib. All members '
    'are stated in terms of the same library notions, the anchors. You get the full text of the anchors, some member '
    'statements, and the description.\n'
    'Answer with JSON only: {"faithful": true or false, "informative": true or false, "problem": "<at most 20 '
    'words, or empty>"}.\n'
    'faithful: what the description says about the anchors and the members is correct, with nothing invented.\n'
    'informative: a mathematician who has never seen this library learns from the description what the anchors '
    'are and what kind of facts the members establish, beyond the names.')
ANCHOR_CHARS, UNIT_CHARS, MEMBER_NAMES, MEMBER_STATEMENTS = 1500, 2500, 20, 8


# ---------------------------------------------------------------- units

def text_of(name, kind, typ, body, fields):
    if kind in ('theorem', 'lemma'):
        return f'theorem {name} :\n{typ}'
    if fields:
        return f'structure {name} :\n{typ}\nfields:\n' + '\n'.join(f'  {m} : {t}' for m, t in fields)
    return f'def {name} :\n{typ} :=\n{body}'


def build_units(args):
    import duckdb
    src = lambda p: f"read_parquet('{p}')" if str(p).endswith('.parquet') else f"read_csv('{p}', header=true, all_varchar=true)"
    con = duckdb.connect()
    con.execute(f"create table ent as select * from read_csv('{args.entries}', header=true, all_varchar=true)")
    con.execute(f"create table grp as select * from read_csv('{args.groups_table}', header=true, all_varchar=true)")
    con.execute(f'create table txt as select name, kind, type, body from {src(args.declarations)}')
    con.execute('create table part (parent varchar, member varchar)')
    if args.members:
        con.execute(f'insert into part select parent, member from {src(args.members)}')
    con.execute('''create table anchor as select "group" as g, unnest(string_split(anchors, ' ')) as name from grp''')
    read = lambda p: [line.strip() for line in open(p) if line.strip()] if p else []
    con.execute('create table want (name varchar)')
    con.execute('create table want_group (g varchar)')
    if args.only:
        con.executemany('insert into want values (?)', [[n] for n in read(args.only)])
    if args.groups:
        con.executemany('insert into want_group values (?)', [[g] for g in read(args.groups)])
    if not args.only and not args.groups:
        con.execute('insert into want select name from ent')
        con.execute('insert into want_group select "group" from grp where cast(members as int) >= 2')
    # Anchors are described before the units that use them: add them, level by level.
    con.execute('insert into want select distinct a.name from anchor a join want_group w on w.g = a.g')
    while True:
        added = con.execute('''insert into want select distinct a.name from want w join ent e on e.name = w.name
            join anchor a on a.g = e."group" where a.name not in (select name from want)''').fetchall()[0][0]
        if not added:
            break
    fields = {}
    for parent, member, typ in con.execute('''select p.parent, p.member, t.type from part p join txt t on t.name = p.member
            where p.parent in (select name from want) or p.parent in (select name from anchor)''').fetchall():
        fields.setdefault(parent, []).append((member, typ))
    info = {}
    for name, kind, typ, body, carry in con.execute('''select t.name, t.kind, t.type, t.body, e.statement_carry
            from txt t join ent e on e.name = t.name
            where t.name in (select name from want) or t.name in (select name from anchor a join want_group w on w.g = a.g)''').fetchall():
        info[name] = {'name': name, 'kind': kind, 'carry': carry,
                      'text': text_of(name, kind, typ, body, fields.get(name, [])[:12])}
    level = lambda n: int(info[n]['carry']) if info[n]['carry'].isdigit() else 10 ** 9
    anchors_of = {}
    for name, a in con.execute('''select e.name, a.name from ent e join anchor a on a.g = e."group"
            where e.name in (select name from want)''').fetchall():
        anchors_of.setdefault(name, []).append(a)
    n = 0
    with open(args.out, 'w') as out:
        for name in sorted({r[0] for r in con.execute('select distinct name from want').fetchall()} & set(info), key=level):
            u = info[name]
            context = [{'name': a, 'kind': info[a]['kind'], 'text': info[a]['text'][:ANCHOR_CHARS]}
                       for a in sorted(anchors_of.get(name, []), key=level) if a in info]
            out.write(json.dumps({'id': name, 'kind': 'theorem' if u['kind'] in ('theorem', 'lemma') else 'definition',
                                  'standalone': u['carry'] == '0', 'text': u['text'][:UNIT_CHARS], 'context': context},
                                 ensure_ascii=False) + '\n')
            n += 1
        for g, count, names in con.execute('''select "group", members, anchors from grp
                where "group" in (select g from want_group)''').fetchall():
            members = con.execute('''select e.name, t.kind, t.type from ent e join txt t on t.name = e.name
                where e."group" = ? order by hash(e.name) limit ?''', [g, MEMBER_NAMES]).fetchall()
            out.write(json.dumps({'id': g, 'kind': 'group', 'member_count': int(count),
                                  'anchors': [{'name': a, 'kind': info[a]['kind'], 'text': info[a]['text'][:ANCHOR_CHARS]}
                                              for a in sorted(names.split(), key=level)],
                                  'members': [{'name': m, 'text': f'{k} {m} :\n{(t or "")[:500]}'} for m, k, t in members]},
                                 ensure_ascii=False) + '\n')
            n += 1
    print(n, 'units written to', args.out)


# ---------------------------------------------------------------- requests

def ask(args, system, user, as_json):
    body = {'model': args.model, 'temperature': 0, 'max_tokens': args.max_tokens, 'usage': {'include': True},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user[:14000]}]}
    if args.reasoning:
        body['reasoning'] = json.loads(args.reasoning)
    last = ''
    for attempt in range(3):
        try:
            req = urllib.request.Request(args.endpoint, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ[args.key_env], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=70).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            out = json.loads(text[text.find('{'): text.rfind('}') + 1]) if as_json else ' '.join(text.split())
            if out:
                return {'out': out, 'cost': (r.get('usage') or {}).get('cost') or 0}
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            last = f'HTTP {e.code}'; time.sleep(2 + 2 * attempt)
        except Exception as e:  # noqa: BLE001  (a failed item is retried on the next run)
            last = type(e).__name__; time.sleep(1)
    return {'error': last}


def load(path, key='id'):
    return {r[key]: r for r in map(json.loads, open(path))} if os.path.exists(path) else {}


def run(args, jobs, out_path, as_json, field):
    """jobs: (id, system, user). Appends {'id', field, 'model', 'cost'} lines; returns how many are left."""
    deadline = time.time() + args.seconds
    def one(job):
        return job[0], (ask(args, job[1], job[2], as_json) if time.time() < deadline else {'error': 'time'})
    done = 0
    with open(out_path, 'a') as out, concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        for uid, r in pool.map(one, jobs):
            if 'out' in r:
                out.write(json.dumps({'id': uid, field: r['out'], 'model': args.model, 'cost': r['cost']}, ensure_ascii=False) + '\n')
                done += 1
    return len(jobs) - done


def full_text(u):
    if u['kind'] == 'group':
        return ('ANCHORS\n' + '\n'.join(a['text'] for a in u['anchors']) + '\n\nMEMBER STATEMENTS\n'
                + '\n'.join(m['text'][:400] for m in u['members']))
    return u['text'] + ('\n\nCONTEXT\n' + '\n'.join(f"[{i}] {a['text']}" for i, a in enumerate(u['context'], 1)) if u['context'] else '')


def write(args):
    units, have = load(args.units), load(args.out)
    jobs = []
    for uid, u in units.items():
        if uid in have or u['kind'] == 'group':
            continue
        if u['kind'] == 'theorem' and u.get('standalone', not u['context']):
            jobs.append((uid, STANDALONE, u['text']))
        else:
            jobs.append((uid, DECLARATION, full_text(u)))
    left = run(args, jobs, args.out, False, 'gloss')
    have = load(args.out)
    jobs = []
    for uid, u in units.items():
        if u['kind'] != 'group' or uid in have or any(a['name'] not in have for a in u['anchors']):
            continue
        head = 'ANCHORS\n' + '\n'.join(f"`{a['name']}` ({a['kind']}): {have[a['name']]['gloss']}" for a in u['anchors'])
        user = (f"{head}\n\nMEMBERS: {u['member_count']} in all. Names of {len(u['members'])} of them:\n"
                + '\n'.join(m['name'] for m in u['members'])
                + '\n\nStatements of some members:\n' + '\n'.join(m['text'] for m in u['members'][:MEMBER_STATEMENTS]))
        jobs.append((uid, GROUP, user))
    left += run(args, jobs, args.out, False, 'gloss')
    have = load(args.out)
    print(f'descriptions in {args.out}: {len(have)} of {len(units)}; failed or out of time in this run: {left}')


def check(args):
    units, glosses, have = load(args.units), load(args.descriptions), load(args.out)
    jobs = [(uid, CHECK_GROUP if units[uid]['kind'] == 'group' else CHECK_DECLARATION,
             full_text(units[uid]) + '\n\nDESCRIPTION\n' + g['gloss'])
            for uid, g in glosses.items() if uid in units and uid not in have]
    left = run(args, jobs, args.out, True, 'check')
    print(f'checks in {args.out}: {len(load(args.out))} of {len(glosses)}; failed or out of time in this run: {left}')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='command', required=True)
    u = sub.add_parser('units')
    u.add_argument('declarations'); u.add_argument('entries'); u.add_argument('groups_table'); u.add_argument('out')
    u.add_argument('--members'); u.add_argument('--only'); u.add_argument('--groups')
    for name in ('write', 'check'):
        p = sub.add_parser(name)
        p.add_argument('units')
        if name == 'check':
            p.add_argument('descriptions')
        p.add_argument('out')
        p.add_argument('--model', default='anthropic/claude-haiku-5.5')
        p.add_argument('--endpoint', default='https://openrouter.ai/api/v1/chat/completions')
        p.add_argument('--key-env', default='OPENROUTER_API_KEY')
        p.add_argument('--reasoning', default='{"enabled": false}', help='JSON passed as the `reasoning` field; empty to omit')
        p.add_argument('--max-tokens', type=int, default=300)
        p.add_argument('--seconds', type=float, default=3600)
        p.add_argument('--workers', type=int, default=24)
    args = ap.parse_args()
    {'units': build_units, 'write': write, 'check': check}[args.command](args)


if __name__ == '__main__':
    main()
