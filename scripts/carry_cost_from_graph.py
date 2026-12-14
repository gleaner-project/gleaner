"""Declarations, carry cost and groups from a dependency graph (step 1, list).

Use this script when a dependency graph of the artifact is available: one extracted from
compiled output, or a published data set. Without a graph, compile_check_statements.py
gives the statement-level answer for theorem statements from source alone.

Input tables (Parquet or CSV):
    declarations   name, kind, module, start_line, end_line; optional is_instance, is_external
    edges          src, dst, kind; `type` when the statement of src mentions dst,
                   `body` when its value or its proof mentions dst
    members        optional; parent, member (fields and constructors, counted with the parent)

Usage:
    python carry_cost_from_graph.py <declarations> <edges> <out dir>
        [--members FILE] [--main NAME ...] [--cap 3000] [--group-cap 30]

Output:
    entries.csv    one row per entry: name, kind, module, start_line, end_line, is_instance,
                   used_by, used_by_main, statement_carry, proof_carry, proof_carry_lines,
                   proof_carry_files, group, proof_uses (number of theorems of the artifact
                   that the proof cites directly), base_definitions_only (1 when the statement
                   needs only definitions built from the base library)
    groups.csv     one row per distinct non-empty statement set of at most --group-cap
                   members: group, members, anchors, anchor_kinds, anchor_lines
    concepts.csv   one row per definition that the statement of another declaration needs,
                   with the number of declarations that need it, most needed first
    proof_uses.csv for every theorem whose proof cites theorems of the artifact: their names
    splits.csv     standalone theorems by size of the proof set and by own length
    summary.json   the counts printed at the end

gleaner_core.py runs this script together with the version record and writes a report.

A set with more than --cap members is not enumerated; its size is written as `>cap`.
Requires duckdb, numpy and scipy.
"""
import argparse
import csv
import hashlib
import json
import pathlib
import time

import duckdb
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order, connected_components

THEOREMS = {'theorem', 'lemma'}
DEFINITIONS = {'def', 'abbrev', 'structure', 'class', 'inductive', 'instance', 'opaque'}


def source(path):
    path = str(path)
    return f"read_parquet('{path}')" if path.endswith('.parquet') else f"read_csv('{path}', header=true)"


def load(declarations, edges, members, every_kind=False):
    """Entries with integer identifiers, and the edges between them as arrays. For a Lean artifact
    the entries are the theorems and definitions; with `every_kind` every row of the table is an entry."""
    con = duckdb.connect()
    columns = {row[0] for row in con.execute(f'describe select * from {source(declarations)}').fetchall()}
    external = 'where not is_external' if 'is_external' in columns else ''
    instance = 'is_instance' if 'is_instance' in columns else 'false'
    keep = 'true' if every_kind else 'kind in (' + ', '.join(f"'{k}'" for k in sorted(THEOREMS | DEFINITIONS)) + ')'
    con.execute(f'''create table listed as
        select name, kind, module, start_line, end_line, {instance} as is_instance
        from {source(declarations)} {external}''')
    # A field or a constructor is counted with the declaration it belongs to: it is not an
    # entry of its own, and a reference to it is a reference to its parent.
    con.execute('create table part (parent varchar, member varchar)')
    if members:
        con.execute(f'insert into part select distinct parent, member from {source(members)}')
    con.execute(f'''create table entry as
        select row_number() over (order by module, start_line, name) - 1 as id, *
        from (select * from listed where {keep} and name not in (select member from part)
              qualify row_number() over (partition by name order by module, start_line) = 1)''')
    repeated = con.execute(f'''select count(*) from (select name from listed where {keep}
        group by name having count(*) > 1)''').fetchall()[0][0]
    con.execute('''create table node as select name, id from entry
        union select p.member, e.id from part p join entry e on e.name = p.parent''')
    # Self-references and repeated edges are removed afterwards, on integers. Inside the join
    # on names they cost far more memory, and some DuckDB versions then plan the join badly.
    con.execute(f'''create table edge as
        select s.id as src, d.id as dst, x.kind = 'body' as body
        from {source(edges)} x join node s on s.name = x.src join node d on d.name = x.dst''')
    entries = con.execute('''select name, kind, module, start_line, end_line, is_instance
        from entry order by id''').fetchall()
    src, dst, body = (np.asarray(col) for col in con.execute('select src, dst, body from edge').fetchnumpy().values())
    n = len(entries)
    code = np.unique(((src.astype(np.int64) * n + dst.astype(np.int64)) * 2 + body.astype(np.int64))[src != dst])
    return entries, code // 2 // n, code // 2 % n, (code % 2).astype(bool), repeated


def descendants(n, src, dst, cap, visit):
    """Call visit(members, closure) for every strongly connected component, dependencies first.

    `closure` is the sorted array of everything reachable from the component, its own members
    included, or None when that is more than `cap` + 1 declarations."""
    graph = csr_matrix((np.ones(len(src), np.int8), (src, dst)), shape=(n, n))
    count, label = connected_components(graph, directed=True, connection='strong')
    order = np.argsort(label, kind='stable')
    start = np.searchsorted(label[order], np.arange(count + 1))
    cs, cd = label[src].astype(np.int64), label[dst].astype(np.int64)
    pairs = np.unique(cs[cs != cd] * count + cd[cs != cd])
    cs, cd = pairs // count, pairs % count
    child_start = np.searchsorted(cs, np.arange(count + 1))
    by_child = np.argsort(cd, kind='stable')
    parent, parent_start = cs[by_child], np.searchsorted(cd[by_child], np.arange(count + 1))
    todo = np.diff(child_start).copy()      # dependencies not processed yet
    waiting = np.diff(parent_start).copy()  # dependents not processed yet
    closure, over = [None] * count, np.zeros(count, bool)
    stack = np.flatnonzero(todo == 0).tolist()
    while stack:
        c = stack.pop()
        members = order[start[c]:start[c + 1]]
        children = cd[child_start[c]:child_start[c + 1]].tolist()
        if any(over[k] for k in children):
            over[c] = True
        else:
            found = np.unique(np.concatenate([closure[k] for k in children] + [members])) if children else np.sort(members)
            if len(found) - 1 > cap:
                over[c] = True
            else:
                closure[c] = found
        visit(members, closure[c])
        for k in children:
            waiting[k] -= 1
            if waiting[k] == 0:
                closure[k] = None
        if waiting[c] == 0:
            closure[c] = None
        for p in parent[parent_start[c]:parent_start[c + 1]].tolist():
            todo[p] -= 1
            if todo[p] == 0:
                stack.append(p)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('declarations')
    ap.add_argument('edges')
    ap.add_argument('out')
    ap.add_argument('--members')
    ap.add_argument('--main', nargs='*', default=[])
    ap.add_argument('--cap', type=int, default=3000)
    ap.add_argument('--group-cap', type=int, default=30)
    ap.add_argument('--theorem-kinds', nargs='*',
                    help='kinds whose statement and body are told apart; default: theorem, lemma. '
                         'For a code base this is the kind of the functions')
    args = ap.parse_args(argv)
    began = time.time()
    entries, src, dst, body, repeated = load(args.declarations, args.edges, args.members, bool(args.theorem_kinds))
    n = len(entries)
    names = [e[0] for e in entries]
    theorem_kinds = set(args.theorem_kinds) if args.theorem_kinds else THEOREMS
    is_theorem = np.array([e[1] in theorem_kinds for e in entries])
    lines = np.array([max(0, (e[4] or 0) - (e[3] or 0) + 1) for e in entries], np.int64)
    module_id = np.unique([e[2] or '' for e in entries], return_inverse=True)[1]
    print(f'{n} entries, {len(src)} edges, loaded in {time.time() - began:.0f} s', flush=True)

    pairs = np.unique(src * n + dst)
    used_by = np.bincount(pairs % n, minlength=n)
    used_by_main = np.zeros(n, bool)
    if args.main:
        index = {name: i for i, name in enumerate(names)}
        graph = csr_matrix((np.ones(len(pairs), np.int8), (pairs // n, pairs % n)), shape=(n, n))
        missing = [name for name in args.main if name not in index]
        if missing:
            raise SystemExit('main results not among the entries: ' + ', '.join(missing))
        for name in args.main:
            used_by_main[breadth_first_order(graph, index[name], directed=True, return_predecessors=False)] = True

    # Statement set: a theorem brings what its statement mentions; a definition brings
    # what its statement and its body mention.
    in_statement = ~body | ~is_theorem[src]
    statement_carry = np.full(n, -1, np.int64)
    group_of = np.full(n, -1, np.int64)
    groups, group_members = {}, []

    def statement_visit(members, closure):
        if closure is None:
            return
        statement_carry[members] = len(closure) - 1
        if 1 <= len(closure) - 1 <= args.group_cap:
            for d in members.tolist():
                key = closure[closure != d].tobytes()
                g = groups.setdefault(key, len(groups))
                if g == len(group_members):
                    group_members.append(0)
                group_members[g] += 1
                group_of[d] = g

    descendants(n, src[in_statement], dst[in_statement], args.cap, statement_visit)
    print(f'statement sets done at {time.time() - began:.0f} s', flush=True)

    proof_carry = np.full(n, -1, np.int64)
    proof_lines = np.full(n, -1, np.int64)
    proof_files = np.full(n, -1, np.int64)

    def proof_visit(members, closure):
        if closure is None:
            return
        proof_carry[members] = len(closure) - 1
        total = int(lines[closure].sum())
        for d in members.tolist():
            proof_lines[d] = total - lines[d]
            proof_files[d] = len(np.unique(module_id[closure[closure != d]]))

    descendants(n, src, dst, args.cap, proof_visit)
    print(f'proof sets done at {time.time() - began:.0f} s', flush=True)

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    anchors = [None] * len(groups)
    for key, g in groups.items():
        anchors[g] = np.frombuffer(key, dtype=np.int64)
    group_id = [hashlib.sha1('\n'.join(sorted(names[i] for i in a)).encode()).hexdigest()[:12] for a in anchors]
    show = lambda value: f'>{args.cap}' if value < 0 else int(value)

    # The outline of a proof: the theorems of the artifact that the proof cites directly.
    cites = body & is_theorem[src] & is_theorem[dst]
    by_source = np.argsort(src[cites], kind='stable')
    cite_src, cite_dst = src[cites][by_source], dst[cites][by_source]
    proof_uses = np.bincount(cite_src, minlength=n)
    # A statement that needs only definitions built from the base library: the definitions in
    # its statement set are all standalone, so copying them is all it takes to state it elsewhere.
    base_definition = ~is_theorem & (statement_carry == 0)
    light_group = np.array([bool(base_definition[a].all()) for a in anchors] + [False], bool)
    base_definitions_only = light_group[group_of]          # group_of is -1 outside the groups
    # A concept is a definition of the artifact that the statement of another declaration needs.
    dependents = np.zeros(n, np.int64)
    for g, a in enumerate(anchors):
        dependents[a] += group_members[g]
    with open(out / 'entries.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['name', 'kind', 'module', 'start_line', 'end_line', 'is_instance', 'used_by', 'used_by_main',
                    'statement_carry', 'proof_carry', 'proof_carry_lines', 'proof_carry_files', 'group',
                    'proof_uses', 'base_definitions_only'])
        for i, e in enumerate(entries):
            w.writerow([*e[:5], int(bool(e[5])), int(used_by[i]), int(used_by_main[i]), show(statement_carry[i]),
                        show(proof_carry[i]), show(proof_lines[i]) if proof_carry[i] >= 0 else '',
                        show(proof_files[i]) if proof_carry[i] >= 0 else '', group_id[group_of[i]] if group_of[i] >= 0 else '',
                        int(proof_uses[i]) if is_theorem[i] else '', int(base_definitions_only[i])])
    with open(out / 'groups.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['group', 'members', 'anchors', 'anchor_kinds', 'anchor_lines'])
        for g in sorted(range(len(groups)), key=lambda g: (-group_members[g], [names[i] for i in anchors[g]])):
            a = anchors[g]
            w.writerow([group_id[g], group_members[g], ' '.join(names[i] for i in a),
                        ' '.join(entries[i][1] for i in a), int(lines[a].sum())])

    concepts = sorted((i for i in np.nonzero(dependents)[0].tolist() if not is_theorem[i]),
                      key=lambda i: (-int(dependents[i]), names[i]))
    with open(out / 'concepts.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['name', 'kind', 'module', 'start_line', 'dependents', 'statement_carry', 'used_by_main'])
        for i in concepts:
            w.writerow([names[i], entries[i][1], entries[i][2], entries[i][3], int(dependents[i]),
                        show(statement_carry[i]), int(used_by_main[i])])
    # Coverage by concepts: the grouped declarations whose statement set holds one of the K most needed concepts.
    concept_rank = np.full(n, n, np.int64)
    concept_rank[concepts] = np.arange(len(concepts))
    best_rank = np.array([int(concept_rank[a].min()) for a in anchors], np.int64)
    concept_coverage = {str(k): int(np.asarray(group_members, np.int64)[best_rank < k].sum()) for k in (100, 1000, 5000, 20000)}
    first, last = np.searchsorted(cite_src, np.arange(n)), np.searchsorted(cite_src, np.arange(n), side='right')
    with open(out / 'proof_uses.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['name', 'uses'])
        for i in np.nonzero(proof_uses)[0].tolist():
            w.writerow([names[i], ' '.join(names[j] for j in cite_dst[first[i]:last[i]].tolist())])
    # Standalone theorems by what the proof needs and by their own length: a ready split for
    # people who test provers.
    split_count = {}
    with open(out / 'splits.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['name', 'proof_set', 'length'])
        for i in np.nonzero(is_theorem & (statement_carry == 0))[0].tolist():
            a = 'empty' if proof_carry[i] == 0 else '1 to 10' if 0 < proof_carry[i] <= 10 else 'larger'
            b = 'at most 9 lines' if lines[i] <= 9 else '10 to 29 lines' if lines[i] <= 29 else '30 lines or more'
            w.writerow([names[i], a, b])
            split_count[f'{a} | {b}'] = split_count.get(f'{a} | {b}', 0) + 1

    def shares(values, marks):
        known = values[values >= 0]
        return {f'<={m}': round(float((known <= m).sum()) / len(values), 4) for m in marks} if len(values) else {}

    is_instance = np.array([bool(e[5]) for e in entries])
    plain_definition = ~is_theorem & ~is_instance
    members_count = np.array(group_members, np.int64)
    summary = {
        'entries': n, 'theorems': int(is_theorem.sum()), 'definitions': int((~is_theorem).sum()),
        'definitions_that_are_instances': int((is_instance & ~is_theorem).sum()),
        'names_declared_more_than_once': int(repeated), 'edges': int(len(src)),
        'theorems_standalone': int((statement_carry[is_theorem] == 0).sum()),
        'theorem_statement_carry': shares(statement_carry[is_theorem], [0, 1, 2, 3, 5, 10, 20, 30]),
        'theorem_proof_carry': shares(proof_carry[is_theorem], [0, 1, 3, 5, 10, 20, 50, 100, 500, 3000]),
        'standalone_theorem_proof_carry': shares(proof_carry[is_theorem & (statement_carry == 0)], [0, 1, 3, 5, 10, 100]),
        'definitions_bringing_nothing': int((statement_carry[plain_definition] == 0).sum()),
        'definition_statement_carry': shares(statement_carry[plain_definition], [0, 3, 10]),
        'statement_sets_not_enumerated': int((statement_carry < 0).sum()),
        'proof_sets_not_enumerated': int((proof_carry < 0).sum()),
        'theorems_needing_only_base_definitions': int((is_theorem & base_definitions_only).sum()),
        'theorem_proof_uses': shares(proof_uses[is_theorem], [0, 3, 10]),
        'concepts': len(concepts),
        'concepts_built_from_base_library': int(sum(1 for i in concepts if statement_carry[i] == 0)),
        'concepts_with_100_or_more_dependents': int(sum(1 for i in concepts if dependents[i] >= 100)),
        'entries_covered_by_most_needed_concepts': concept_coverage,
        'standalone_theorem_splits': split_count,
        'groups': len(groups), 'entries_in_groups': int((group_of >= 0).sum()),
        'groups_with_2_or_more': int((members_count >= 2).sum()),
        'groups_with_5_or_more': int((members_count >= 5).sum()),
        'entries_in_groups_with_5_or_more': int(members_count[members_count >= 5].sum()),
        'largest_group': int(members_count.max()) if len(members_count) else 0,
        'used_by_main': int(used_by_main.sum()), 'theorems_not_used_by_main': int((is_theorem & ~used_by_main).sum()),
        'standalone_theorems_not_used_by_main': int((is_theorem & ~used_by_main & (statement_carry == 0)).sum()),
        'seconds': round(time.time() - began),
    }
    proof_known = proof_lines[is_theorem & (proof_carry >= 0)]
    if len(proof_known):
        summary['theorem_proof_carry_lines'] = {f'p{q}': int(np.percentile(proof_known, q)) for q in (50, 75, 90)}
    (out / 'summary.json').write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    return summary


if __name__ == '__main__':
    main()
