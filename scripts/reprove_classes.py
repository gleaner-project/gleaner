"""Classes of theorems of the first release by what proving them again would take. No model is used.

    python scripts/reprove_classes.py

Reads results/riemann-hypothesis-first-release/entries.csv.gz. For each theorem, the lines to rewrite are
the lines of the theorem itself (end_line - start_line + 1) and, where its proof set is not empty, the
lines of the declarations in its proof set (proof_carry_lines). Proof sets larger than 3,000 declarations
were not enumerated by the core (proof_carry starts with '>'); for those the script gives a lower bound
from the mean number of lines per declaration of the first release.

Writes results/riemann-hypothesis-first-release/reprove_classes.json.
"""
import csv
import gzip
import json
import os
import statistics

FIRST_DIR = 'results/riemann-hypothesis-first-release'
LIMIT = 3000


def stats(xs):
    return {'theorems': len(xs), 'lines_median': statistics.median(xs), 'lines_mean': round(statistics.mean(xs), 1)}


def main():
    csv.field_size_limit(10 ** 9)
    a, b, c, large = [], [], [], 0
    lines_total = json.load(open(os.path.join(FIRST_DIR, 'source_counts.json')))['lines']
    declarations = json.load(open(os.path.join(FIRST_DIR, 'summary.json')))['entries']
    with gzip.open(os.path.join(FIRST_DIR, 'entries.csv.gz'), 'rt', encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            if r['kind'] != 'theorem':
                continue
            own = int(r['end_line']) - int(r['start_line']) + 1
            pc = r['proof_carry']
            if pc.startswith('>'):
                large += 1
                continue
            rewrite = own + int(r['proof_carry_lines'] or 0)
            if r['statement_carry'] == '0' and pc == '0':
                a.append(own)
            elif r['statement_carry'] == '0' and pc not in ('', '0'):
                b.append(rewrite)
            if '.PublishedTheorems.' in '.' + r['module'] + '.' and pc != '':
                c.append(rewrite)
    per_decl = lines_total / declarations
    out = {'what': __doc__.split('\n')[0] + ' Made by scripts/reprove_classes.py.',
           'standalone_proof_needs_only_base_library': stats(a),
           'standalone_proof_uses_content_of_the_proof': stats(b),
           'published_theorems_folder_proof_set_at_most_3000': stats(c),
           'proof_set_larger_than_3000': {'theorems': large, 'lines_per_declaration_of_the_first_release': round(per_decl, 2),
                                          'lines_at_least': round(LIMIT * per_decl)}}
    json.dump(out, open(os.path.join(FIRST_DIR, 'reprove_classes.json'), 'w', encoding='utf-8'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
