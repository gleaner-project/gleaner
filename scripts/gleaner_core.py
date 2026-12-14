"""The core of Gleaner in one command (step 1, list).

Input: the version record of the artifact and its dependency graph. Output: one row per
declaration with its carry cost and its group, the groups, and a short report. No language
model, no GPU and no account are needed.

Usage:
    python gleaner_core.py <version.json> <declarations> <edges> <out dir>
        [--members FILE] [--cap 3000] [--group-cap 30] [--date YYYY-MM-DD]

    version.json   the version record: artifact, repository, commit, version_kind,
                   toolchain, base_library, base_commit, main_results, licence, sources
    declarations   table with name, kind, module, start_line, end_line (Parquet or CSV)
    edges          table with src, dst, kind (`type` or `body`)

Written to <out dir>:
    version.json    the version record, as given
    entries.csv     every declaration with statement_carry, proof_carry and group
    groups.csv      the groups, largest first
    concepts.csv    the definitions that other statements need, most needed first
    proof_uses.csv  the theorems of the artifact that each proof cites directly
    splits.csv      standalone theorems by size of the proof set and by own length
    summary.json    the counts
    coverage.json   what each step was given and what it processed
    report.md       the counts as a page that can be published with the artifact

Try it on the example that comes with the repository:
    python scripts/gleaner_core.py examples/tiny/version.json examples/tiny/declarations.csv \\
        examples/tiny/edges.csv out
"""
import argparse
import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import carry_cost_from_graph  # noqa: E402

REQUIRED = ['artifact', 'repository', 'commit', 'version_kind', 'toolchain', 'base_library', 'base_commit',
            'main_results', 'licence', 'sources']


def percent(part, whole):
    return f'{100 * part / whole:.1f}%' if whole else 'n/a'


def table(rows):
    return ['| | |', '|---|---|'] + [f'| {a} | {b} |' for a, b in rows]


def report(version, s, cap, group_cap):
    theorems, entries = s['theorems'], s['entries']
    share = lambda d, k: f"{100 * d[k]:.1f}%" if k in d else 'n/a'
    sc, pc, sp = s['theorem_statement_carry'], s['theorem_proof_carry'], s['standalone_theorem_proof_carry']
    out = [f"# Core report for {version['artifact']}", '',
           'Made with Gleaner, step 1 (list). The carry cost of a declaration is what has to come along when it is used '
           'elsewhere. The statement set holds the declarations of the artifact that its statement needs; the proof set '
           'holds those that the declaration together with its proof needs. A declaration is standalone when its '
           'statement set is empty: it can be stated with the base library alone.', '',
           '## Version', '']
    out += table([('Artifact', version['artifact']), ('Repository', version['repository']), ('Commit', f"`{version['commit']}`"),
                  ('Kind of version', version['version_kind']), ('Toolchain', version['toolchain']),
                  ('Base library', f"{version['base_library']} at `{version['base_commit']}`"),
                  ('Main results', ', '.join(f'`{m}`' for m in version['main_results']) or 'none named'),
                  ('Licence', version['licence'])]
                 + ([('Kinds counted as theorems below (a statement, and a body that is told apart from it)',
                      ', '.join(version['kinds_with_a_body']))] if version.get('kinds_with_a_body') else []))
    out += ['', '## Declarations', '']
    out += table([('Declarations', f"{entries:,}"), ('Theorems', f"{theorems:,}"),
                  ('Definitions', f"{s['definitions']:,}, of which {s['definitions_that_are_instances']:,} are instances"),
                  ('Dependencies between them', f"{s['edges']:,}")])
    out += ['', '## What must come along', '']
    out += table([('Standalone theorems', f"{s['theorems_standalone']:,} ({percent(s['theorems_standalone'], theorems)} of the theorems)"),
                  ('Theorems whose statement needs at most 3 declarations of the artifact', share(sc, '<=3')),
                  ('Theorems whose statement needs at most 10', share(sc, '<=10')),
                  ('Standalone theorems whose proof needs nothing from the artifact', share(sp, '<=0')),
                  ('Standalone theorems whose proof needs at most 10 declarations', share(sp, '<=10')),
                  ('Theorems whose proof needs at most 10 declarations', share(pc, '<=10')),
                  ('Theorems that are not standalone and need only definitions built from the base library',
                   f"{s['theorems_needing_only_base_definitions']:,}"),
                  ('Theorems whose proof cites at most 3 theorems of the artifact directly', share(s['theorem_proof_uses'], '<=3')),
                  ('Definitions built from the base library alone', f"{s['definitions_bringing_nothing']:,}"),
                  (f'Statement sets with more than {cap:,} members, not enumerated', f"{s['statement_sets_not_enumerated']:,}"),
                  (f'Proof sets with more than {cap:,} members, not enumerated', f"{s['proof_sets_not_enumerated']:,}")])
    out += ['', '## Groups and concepts', '',
            f'Declarations with the same non-empty statement set of at most {group_cap} members form a group: they become '
            'usable together once that set is carried over.', '']
    out += table([('Groups', f"{s['groups']:,}, holding {s['entries_in_groups']:,} declarations"),
                  ('Groups with at least 2 members', f"{s['groups_with_2_or_more']:,}"),
                  ('Groups with at least 5 members', f"{s['groups_with_5_or_more']:,}, holding {s['entries_in_groups_with_5_or_more']:,} declarations"),
                  ('Largest group', f"{s['largest_group']:,} declarations"),
                  ('Concepts: definitions that the statement of another declaration needs', f"{s['concepts']:,}"),
                  ('Concepts needed by at least 100 declarations', f"{s['concepts_with_100_or_more_dependents']:,}")]
                 + [(f'Grouped declarations whose statement set holds one of the {int(k):,} most needed concepts',
                     f"{v:,} ({percent(v, s['entries_in_groups'])})")
                    for k, v in s['entries_covered_by_most_needed_concepts'].items()])
    if version['main_results']:
        out += ['', '## Use by the main results', '']
        out += table([('Declarations the main results depend on', f"{s['used_by_main']:,} ({percent(s['used_by_main'], entries)})"),
                      ('Theorems the main results do not depend on', f"{s['theorems_not_used_by_main']:,}"),
                      ('Of these, standalone', f"{s['standalone_theorems_not_used_by_main']:,}")])
    out += ['', '## Files', '',
            '`entries.csv` has one row per declaration; `groups.csv` lists the groups with their anchors; '
            '`concepts.csv` lists the concepts, most needed first; `proof_uses.csv` gives the theorems each proof cites; '
            '`splits.csv` sorts the standalone theorems by what their proof needs and by length; '
            '`summary.json` and `coverage.json` hold the counts above in machine-readable form.', '']
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('version')
    ap.add_argument('declarations')
    ap.add_argument('edges')
    ap.add_argument('out')
    ap.add_argument('--members')
    ap.add_argument('--cap', type=int, default=3000)
    ap.add_argument('--group-cap', type=int, default=30)
    ap.add_argument('--date', default=datetime.date.today().isoformat(), help='date written to coverage.json; default: today')
    args = ap.parse_args()
    version = json.loads(pathlib.Path(args.version).read_text())
    missing = [k for k in REQUIRED if k not in version]
    if missing:
        raise SystemExit('version record lacks: ' + ', '.join(missing))
    argv = [args.declarations, args.edges, args.out, '--cap', str(args.cap), '--group-cap', str(args.group_cap)]
    if args.members:
        argv += ['--members', args.members]
    if version['main_results']:
        argv += ['--main', *version['main_results']]
    if version.get('kinds_with_a_body'):   # for artifacts that are not proofs: the kind that plays the role of a theorem
        argv += ['--theorem-kinds', *version['kinds_with_a_body']]
    s = carry_cost_from_graph.main(argv)
    out = pathlib.Path(args.out)
    (out / 'version.json').write_text(json.dumps(version, indent=1) + '\n')
    tool = 'gleaner_core.py with carry_cost_from_graph.py'
    graph = [x['where'] for x in version['sources'] if 'graph' in x.get('what', '')]
    if graph:
        tool += '; dependency graph from ' + graph[0]
    today = args.date
    record = lambda step, processed, not_processed: {
        'step': step, 'units_in': s['entries'], 'processed': processed, 'not_processed': not_processed,
        'tool': tool, 'cost_usd': 0, 'time': f"{s['seconds']} s for the whole of step 1", 'date': today}
    over = f'more than {args.cap} members'
    coverage = [
        record('list: declarations', s['entries'], {}),
        record('list: statement sets', s['entries'] - s['statement_sets_not_enumerated'], {over: s['statement_sets_not_enumerated']}),
        record('list: proof sets', s['entries'] - s['proof_sets_not_enumerated'], {over: s['proof_sets_not_enumerated']}),
        record('list: groups', s['entries_in_groups'],
               {'standalone, or a statement set that is not enumerated or has more than '
                f'{args.group_cap} members': s['entries'] - s['entries_in_groups']}),
    ]
    (out / 'coverage.json').write_text(json.dumps(coverage, indent=1) + '\n')
    (out / 'report.md').write_text(report(version, s, args.cap, args.group_cap))
    print(f"\nwritten to {out}: version.json, entries.csv, groups.csv, concepts.csv, proof_uses.csv, splits.csv, summary.json, coverage.json, report.md")


if __name__ == '__main__':
    main()
