"""List the named statements of a namespace and how the artifact reaches each of them. No model is called.

Some artifacts write the published results they rely on as named propositions and collect them in one namespace
or folder. In the Lean proof of the Riemann Hypothesis this is the namespace `GlobalTheory.Published` and the
folder `PublishedTheorems`. A named proposition is a definition whose type is `Prop`: a statement with a name.
For each one this script records where it is, what its statement has to carry along, whether a main result
depends on it, and in which form theorems of the artifact state it:

    exact        a theorem has exactly this proposition as its statement
    conclusion   a theorem has it as its conclusion, after hypotheses
    other        theorems mention it only among their hypotheses or inside another statement
    none         no theorem mentions it in its statement

Input: the declarations table with the columns name, kind, module, start_line, type, is_external, the edges
table (src, dst, kind), and entries.csv.gz from the core. Only names, locations and counts are written.

Usage:
    python scripts/published_statements.py <declarations.parquet> <edges.parquet>
        [--namespace GlobalTheory.Published] [--folder PublishedTheorems]
        [--out results/riemann-hypothesis-first-release]
"""
import argparse
import collections
import csv
import gzip
import json
import os
import re

import duckdb

ORDER = ['exact', 'conclusion', 'other', 'none']


def form(name, namespace, statement):
    """How a theorem with this statement states the proposition `name`."""
    text = ' '.join(statement.split())
    short = name[len(namespace) + 1:]
    head = ''.join(f'(?:{re.escape(p)}\\.)?' for p in namespace.split('.'))
    pat = head + re.escape(short) + r"(?![A-Za-z0-9_.'])"
    if re.fullmatch(pat, text):
        return 'exact'
    if re.fullmatch(pat, re.split(r'\s→\s', text)[-1].strip()):
        return 'conclusion'
    return 'other'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('declarations')
    ap.add_argument('edges')
    ap.add_argument('--namespace', default='GlobalTheory.Published')
    ap.add_argument('--folder', default='PublishedTheorems')
    ap.add_argument('--out', default='results/riemann-hypothesis-first-release')
    args = ap.parse_args()
    csv.field_size_limit(10 ** 9)
    con = duckdb.connect()
    con.sql("set threads=4; set memory_limit='2GB'")
    d, e, ns = args.declarations, args.edges, args.namespace
    con.sql(f"""create table space as select name, kind, type from '{d}' where name like '{ns}.%'
                and kind in ('def', 'abbrev', 'structure') and not coalesce(is_external, false)""")
    in_space = con.sql('select count(*) from space').fetchone()[0]
    con.sql("create table props as select name from space where type = 'Prop'")
    con.sql(f"create table te as select e.src, e.dst from '{e}' e join props p on e.dst = p.name where e.kind = 'type'")
    rows = con.sql(f"""select te.dst, t.name, t.type from te join '{d}' t on t.name = te.src where t.kind = 'theorem'""").fetchall()
    stated = collections.defaultdict(list)
    for prop, thm, statement in rows:
        stated[prop].append((form(prop, ns, statement or ''), thm))
    entries, folder = {}, collections.defaultdict(collections.Counter)
    names = {r[0] for r in con.sql('select name from props').fetchall()}
    marker = '.' + args.folder + '.'
    with gzip.open(os.path.join(args.out, 'entries.csv.gz'), 'rt') as fh:
        for r in csv.DictReader(fh):
            if r['name'] in names:
                entries[r['name']] = r
            if marker in r['module'] + '.':
                sub = (r['module'].split(marker, 1)[1].split('.') + [''])[0] if marker in r['module'] else ''
                c = folder[sub or '(top)']
                c['declarations'] += 1
                c['theorems'] += r['kind'] == 'theorem'
                c['used_by_main'] += r['used_by_main'] == '1'
                c['standalone_theorems'] += r['kind'] == 'theorem' and r['statement_carry'] == '0'
    out = os.path.join(args.out, 'published')
    os.makedirs(out, exist_ok=True)
    count = collections.Counter()
    table = []
    for name in sorted(names):
        forms = stated.get(name, [])
        best = min((f for f, _ in forms), key=ORDER.index) if forms else 'none'
        example = min((t for f, t in forms if f == best), default='')
        r = entries.get(name, {})
        count[best] += 1
        count['used_by_main'] += r.get('used_by_main') == '1'
        count[best + ', used by a main result'] += r.get('used_by_main') == '1'
        table.append({'name': name, 'module': r.get('module', ''), 'start_line': r.get('start_line', ''),
                      'statement_carry': r.get('statement_carry', ''), 'used_by': r.get('used_by', ''),
                      'used_by_main': r.get('used_by_main', ''), 'stated_as': best, 'theorem': example,
                      'theorems_that_mention_it': len(forms)})
    with open(os.path.join(out, 'statements.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    with open(os.path.join(out, 'folders.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['subfolder', 'declarations', 'theorems', 'standalone_theorems', 'used_by_main'])
        for sub, c in sorted(folder.items(), key=lambda kv: -kv[1]['declarations']):
            w.writerow([sub, c['declarations'], c['theorems'], c['standalone_theorems'], c['used_by_main']])
    carry = sorted(int(t['statement_carry']) for t in table if str(t['statement_carry']).isdigit())
    total = collections.Counter()
    for c in folder.values():
        total.update(c)
    summary = {'namespace': ns, 'definitions_in_namespace': in_space, 'named_propositions': len(table),
               'stated_as': {k: count[k] for k in ORDER},
               'used_by_a_main_result': count['used_by_main'],
               'stated_as_and_used_by_a_main_result': {k: count[k + ', used by a main result'] for k in ORDER},
               'statement_carry': {'zero': sum(x == 0 for x in carry), 'at_most_10': sum(x <= 10 for x in carry),
                                   'median': carry[len(carry) // 2] if carry else None,
                                   'not_enumerated': len(table) - len(carry)},
               'folder': args.folder, 'folder_declarations': total['declarations'], 'folder_theorems': total['theorems'],
               'folder_standalone_theorems': total['standalone_theorems'], 'folder_used_by_main': total['used_by_main'],
               'folder_subfolders': len(folder)}
    json.dump(summary, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == '__main__':
    main()
