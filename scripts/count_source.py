"""Count the source files, lines and comments of a Lean project. No model is used.

    python scripts/count_source.py <folder of the source> <output.json> [--commit <commit>] [--repository <url>]

Counts the .lean files under the folder (the .git folder is skipped), their lines, and the comments in
them: documentation comments (/-- ... -/), module documentation (/-! ... -/), other block comments
(/- ... -/) and line comments (--). A comment marker inside a string literal is counted as well, so the
counts of comments are upper bounds. The output holds counts only, no source text.
"""
import argparse
import json
import os
import re


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('folder')
    ap.add_argument('out')
    ap.add_argument('--commit')
    ap.add_argument('--repository')
    a = ap.parse_args()
    n = {'files': 0, 'lean_files': 0, 'lines': 0, 'documentation_comments': 0, 'module_documentation': 0,
         'other_block_comments': 0, 'lines_with_a_line_comment': 0, 'lean_files_with_any_comment': 0}
    for d, ds, fs in os.walk(a.folder):
        ds[:] = [x for x in ds if x != '.git']
        for f in fs:
            n['files'] += 1
            if not f.endswith('.lean'):
                continue
            t = open(os.path.join(d, f), encoding='utf-8', errors='replace').read()
            n['lean_files'] += 1
            n['lines'] += t.count('\n') + (1 if t and not t.endswith('\n') else 0)
            doc, mod = t.count('/--'), t.count('/-!')
            other = len(re.findall(r'/-(?![-!])', t))
            line = sum(1 for x in t.split('\n') if '--' in x.replace('/--', '').replace('--/', ''))
            n['documentation_comments'] += doc
            n['module_documentation'] += mod
            n['other_block_comments'] += other
            n['lines_with_a_line_comment'] += line
            n['lean_files_with_any_comment'] += bool(doc or mod or other or line)
    out = {'what': __doc__.split('\n')[0], 'repository': a.repository, 'commit': a.commit, **n}
    json.dump(out, open(a.out, 'w', encoding='utf-8'), indent=1)
    print(out)


if __name__ == '__main__':
    main()
