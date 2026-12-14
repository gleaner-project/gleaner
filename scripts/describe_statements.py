"""Describe named statements in plain language, with the definitions they rest on. This step calls a model.

A statement of a large proof is often a single name: `theorem everyCharacter : EveryCharacter`. Read alone it
says nothing. This script gives the model the statement together with the definitions of the proof's own
concepts that occur in it, and the definitions that occur in those, so that the description can say what the
statement means.

Two lists can be described:

    --list published   the named propositions listed by published_statements.py (published/statements.csv)
    --list main-line   the theorems on the first levels of the main line (main_line.json)

Input: the declarations table (name, kind, module, type, body, is_external) and the edges table (src, dst,
kind). The statements and definitions are read from these tables, sent to the model, and not stored: the first
release has no licence, so only names, our titles and our descriptions are written.

Usage:
    python scripts/describe_statements.py <declarations.parquet> <edges.parquet> --list published
        [--members members.parquet] [--model anthropic/claude-haiku-5.5] [--limit N]
"""
import argparse
import collections
import concurrent.futures
import csv
import json
import os
import re
import time
import urllib.request

import duckdb

BASE = 'results/riemann-hypothesis-first-release'
AREAS = ['algebraic number theory', 'analytic number theory', 'automorphic forms and representation theory',
         'Galois representations and p-adic Hodge theory', 'algebraic geometry', 'abelian varieties and arithmetic geometry',
         'Arakelov geometry and heights', 'complex and differential geometry', 'Lie groups and harmonic analysis',
         'functional analysis and measure theory', 'commutative and homological algebra', 'other']
COMMON = ("You are given a statement from a large Lean 4 proof of the Riemann Hypothesis, and under it the definitions of the "
          "proof's own concepts that the statement uses, and the definitions that those use. Read the definitions to work out "
          "what the statement means. Write for a mathematician who has not seen this proof. Do not use Lean identifiers. Do not "
          "add facts that the statement and the definitions do not contain. If a concept that matters is not defined in what "
          "you are given, say which part you could not resolve instead of guessing. Answer with a JSON object only.")
TASKS = {
    'published': COMMON + (" The statement is a named proposition: the proof gives a name to a result, usually one from the published "
                           "literature. Fields: \"title\": the result in at most 12 words, as a mathematician would name it. "
                           "\"description\": one or two sentences, at most 70 words, with the hypotheses and the conclusion. "
                           "\"named_after\": the authors or the standard name of the result when the name of the declaration contains "
                           "them (for example CasselmanWallach gives \"Casselman, Wallach\"), otherwise an empty string. "
                           "\"area\": exactly one of: " + '; '.join(AREAS) + '.'),
    'main-line': COMMON + (" The statement is a theorem on the path from the main theorem down into the proof. Fields: \"title\": what the "
                           "theorem establishes, in at most 14 words. \"description\": two or three sentences, at most 90 words, with the "
                           "hypotheses and the conclusion, unfolding the named properties into what they say."),
}


def ask(args, system, user):
    body = {'model': args.model, 'temperature': 0, 'max_tokens': 500, 'usage': {'include': True}, 'reasoning': {'enabled': False},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    for attempt in range(3):
        try:
            req = urllib.request.Request(args.endpoint, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ[args.key_env], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=90).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            u = r.get('usage') or {}
            return json.loads(text[text.find('{'): text.rfind('}') + 1]), u.get('cost') or 0, u.get('prompt_tokens') or 0, u.get('completion_tokens') or 0
        except Exception:  # noqa: BLE001
            time.sleep(2 + 2 * attempt)
    return None, 0, 0, 0


def squeeze(text, n):
    text = re.sub(r'[ \t]+', ' ', text or '').strip()
    return text if len(text) <= n else text[:n] + ' …'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('declarations')
    ap.add_argument('edges')
    ap.add_argument('--list', choices=list(TASKS), required=True)
    ap.add_argument('--members')
    ap.add_argument('--model', default='anthropic/claude-haiku-5.5')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--endpoint', default='https://openrouter.ai/api/v1/chat/completions')
    ap.add_argument('--key-env', default='OPENROUTER_API_KEY')
    args = ap.parse_args()
    if args.list == 'published':
        rows = list(csv.DictReader(open(os.path.join(BASE, 'published', 'statements.csv'), encoding='utf-8')))
        targets = [r['name'] for r in rows]
        depth_two, n1, c1, n2, c2, cap = False, 10, 700, 0, 0, 5000
    else:
        line = json.load(open(os.path.join(BASE, 'main_line.json')))
        rows = line['first_levels']
        targets = [r['name'] for r in rows]
        depth_two, n1, c1, n2, c2, cap = True, 10, 1500, 14, 600, 4000
    if args.limit:
        targets = targets[:args.limit]
    con = duckdb.connect()
    con.sql("set threads=4; set memory_limit='2GB'")
    d, e = args.declarations, args.edges
    con.execute('create table t(name varchar)')
    con.executemany('insert into t values (?)', [(n,) for n in targets])
    con.sql(f"create table own as select name, kind, type, body from '{d}' where not coalesce(is_external, false)")
    con.sql("create table defs as select * from own where kind <> 'theorem'")
    # a theorem is read through its statement; a definition through its statement and its value
    con.sql(f"""create table e1 as select distinct e.src, e.dst from '{e}' e join t on t.name = e.src join own s on s.name = e.src
                join defs x on x.name = e.dst where e.src <> e.dst and (e.kind = 'type' or s.kind <> 'theorem')""")
    con.sql(f"""create table e2 as select distinct e.src, e.dst from '{e}' e join (select distinct dst from e1) a on a.dst = e.src
                join defs x on x.name = e.dst where e.src <> e.dst""")
    need = {r[0] for r in con.sql('select name from t union select dst from e1' + (' union select dst from e2' if depth_two else '')).fetchall()}
    con.execute('create table need(name varchar)')
    con.executemany('insert into need values (?)', [(n,) for n in need])
    info = {r[0]: r[1:] for r in con.sql('select o.name, o.kind, o.type, o.body from own o join need n on n.name = o.name').fetchall()}
    fields = collections.defaultdict(list)
    if args.members:
        for parent, member, typ in con.sql(f"""select m.parent, m.member, o.type from '{args.members}' m join need n on n.name = m.parent
                                               left join own o on o.name = m.member""").fetchall():
            fields[parent].append(f'{member.split(".")[-1]} : {squeeze(typ, 300)}')
    down1, down2 = collections.defaultdict(list), collections.defaultdict(list)
    for s, x in con.sql('select src, dst from e1 order by src, dst').fetchall():
        down1[s].append(x)
    for s, x in con.sql('select src, dst from e2 order by src, dst').fetchall():
        down2[s].append(x)

    def show(name, n):
        kind, typ, body = info.get(name, ('', '', ''))
        text = f'{kind} {name} : {squeeze(typ, n // 2)}'
        if body and kind != 'theorem':
            text += ' := ' + squeeze(body, n)
        if fields.get(name):
            text += ' with fields: ' + '; '.join(fields[name][:8])
        return text

    def one(name):
        kind, typ, body = info.get(name, ('', '', ''))
        stmt = f'{kind} {name} : {squeeze(typ, cap)}' + (f' := {squeeze(body, cap)}' if body and kind != 'theorem' else '')
        if fields.get(name):
            stmt += '\nfields: ' + '; '.join(fields[name][:12])
        # the concepts that occur in the statement come first, in the order of their first mention
        first = sorted(down1.get(name, []), key=lambda x: (stmt.find(x.split('.')[-1]) < 0, stmt.find(x.split('.')[-1])))[:n1]
        second = []
        if depth_two:
            for x in first:
                for y in down2.get(x, []):
                    if y not in first and y not in second and y != name:
                        second.append(y)
        user = 'STATEMENT:\n' + stmt + '\n\nDEFINITIONS IT USES:\n' + ('\n'.join('- ' + show(x, c1) for x in first) or '(none of the proof)')
        if second:
            user += '\n\nDEFINITIONS THAT THOSE USE:\n' + '\n'.join('- ' + show(y, c2) for y in second[:n2])
        answer, cost, tin, tout = ask(args, TASKS[args.list], user)
        return name, answer, cost, tin, tout, len(first), len(second[:n2])

    out, total, tin_all, tout_all = {}, 0.0, 0, 0
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for name, answer, cost, tin, tout, k1, k2 in pool.map(one, targets):
            total += cost
            tin_all += tin
            tout_all += tout
            rec = {'name': name, 'definitions_given': k1 + k2}
            if answer:
                rec['title'] = str(answer.get('title', '')).strip()
                rec['description'] = str(answer.get('description', '')).strip()
                if args.list == 'published':
                    rec['named_after'] = str(answer.get('named_after', '')).strip()
                    area = str(answer.get('area', '')).strip()
                    rec['area'] = area if area in AREAS else 'other'
            else:
                rec['error'] = 'no answer'
            out[name] = rec
    about = ('Titles and descriptions written by a model from the statement and from the definitions it uses. '
             'They have not been checked by a person.')
    meta = {'about': about, 'model': args.model, 'described': sum('title' in r for r in out.values()), 'asked': len(out),
            'model_cost_usd': round(total, 4), 'input_tokens': tin_all, 'output_tokens': tout_all}
    if args.list == 'published':
        for r in rows:
            r.update({k: v for k, v in out.get(r['name'], {}).items() if k != 'name'})
        json.dump({**meta, 'statements': rows}, open(os.path.join(BASE, 'published', 'statements_described.json'), 'w', encoding='utf-8'),
                  indent=1, ensure_ascii=False)
        areas = collections.Counter(r.get('area', '') for r in rows if r.get('title'))
        main_areas = collections.Counter(r.get('area', '') for r in rows if r.get('title') and r.get('used_by_main') == '1')
        with open(os.path.join(BASE, 'published', 'areas.csv'), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh)
            w.writerow(['area', 'named_propositions', 'used_by_a_main_result'])
            for a, n in areas.most_common():
                w.writerow([a, n, main_areas[a]])
        md = ['# Named statements of published results in the first release', '',
              about + ' `stated as` says in which form theorems of the proof state the proposition: `exact` means a theorem has '
              'exactly this statement; `conclusion` means a theorem has it as its conclusion after hypotheses.', '',
              '| Result | Named after | Area | Stated as | A main result depends on it | Statement carries | Lean name |', '|---|---|---|---|---|---|---|']
        for r in sorted(rows, key=lambda r: (r.get('used_by_main') != '1', ['exact', 'conclusion', 'other', 'none'].index(r['stated_as']), r['name'])):
            if r.get('title'):
                md.append(f"| {r['title'].replace('|', '/')} | {r.get('named_after', '')} | {r.get('area', '')} | {r['stated_as']} | "
                          f"{'yes' if r.get('used_by_main') == '1' else 'no'} | {r['statement_carry']} | `{r['name']}` |")
        open(os.path.join(BASE, 'published', 'statements.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    else:
        recs = [{'level': r['level'], 'name': r['name'], 'module': r['module'], **{k: v for k, v in out.get(r['name'], {}).items() if k != 'name'}}
                for r in rows if r['name'] in out]
        json.dump({**meta, 'theorems': recs}, open(os.path.join(BASE, 'main_line_descriptions.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(json.dumps(meta))


if __name__ == '__main__':
    main()
