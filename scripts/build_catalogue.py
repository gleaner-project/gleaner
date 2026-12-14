"""Gleaner: join the listing of step 1 and the compiler check of step 2 into the catalogue.

Usage:
  python build_catalogue.py <declarations csv> <compile check csv> <catalogue csv> [standalone csv]

  <declarations csv>   output of enumerate_declarations.py
  <compile check csv>  output of compile_check_statements.py
  <catalogue csv>      one row per theorem or lemma, without source text
  [standalone csv]     optional: the standalone statements with their docstring and
                       statement text. Write this file only when the license of the
                       project allows its source text to be redistributed.

Columns of the catalogue:
  folder, file, line, name   where the declaration is
  private                    1 when the declaration is marked private
  has_docstring              1 when a docstring precedes the declaration
  standalone                 yes: the statement elaborates against the public library alone
                             no: it needs something the project defines
                             unchecked: the statement could not be cut out or Lean gave no verdict
  check_message              for `no`, the first reason reported
  text_precheck              1 when the text-based pre-check had flagged the statement
"""
import csv
import sys

STANDALONE = {'ok': 'yes', 'fail': 'no', 'skipped': 'unchecked', 'unknown': 'unchecked'}


def main(declarations, check, catalogue, standalone=None):
    with open(check, newline='', encoding='utf-8') as fh:
        verdict = {(r['file'], r['line']): r for r in csv.DictReader(fh)}
    with open(declarations, newline='', encoding='utf-8') as fh:
        rows = list(csv.DictReader(fh))
    out, text = [], []
    for r in rows:
        v = verdict.get((r['file'], r['line']))
        status = STANDALONE[v['status']] if v else 'unchecked'
        base = {'folder': r['layer'], 'file': r['file'], 'line': r['line'], 'name': r['name'],
                'private': r['private'], 'has_docstring': r['has_doc']}
        out.append({**base, 'standalone': status, 'check_message': v['error'] if v else '',
                    'text_precheck': r['portable']})
        if status == 'yes':
            text.append({**base, 'docstring': r['doc'], 'statement': r['signature']})
    for path, table in ((catalogue, out), (standalone, text)):
        if path and table:
            with open(path, 'w', newline='', encoding='utf-8') as fh:
                w = csv.DictWriter(fh, fieldnames=list(table[0].keys()))
                w.writeheader()
                w.writerows(table)
    counts = {}
    for r in out:
        counts[r['standalone']] = counts.get(r['standalone'], 0) + 1
    print(len(out), 'declarations;', counts)


if __name__ == '__main__':
    main(*sys.argv[1:5])
