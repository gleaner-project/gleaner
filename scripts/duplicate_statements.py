"""Cards whose statement is word for word the statement of another card. No model is used.

    GLEANER_STATEMENTS=<statements.jsonl> python scripts/duplicate_statements.py

The statements file is the one that compile_check_statements.py writes (one JSON object per line with
file, line and statement); it holds source text of the consolidated version and is not published. The
statement of a card is compared after removing the keyword and the name of the theorem and normalising
white space, as in make_library_gaps.py. The output holds counts and the card ids of each group of
identical statements, and no source text.

Writes results/riemann-hypothesis-alpoge-0ca81d6/duplicate_statements.json.
"""
import collections
import gzip
import json
import os
import re

CARDS_DIR = 'results/riemann-hypothesis-alpoge-0ca81d6'


def main():
    text = {}
    for line in open(os.environ['GLEANER_STATEMENTS'], encoding='utf-8'):
        r = json.loads(line)
        body = re.sub(r'\s+', ' ', re.sub(r'^\s*(?:theorem|lemma)\s+\S+', '', r['statement'], count=1)).strip()
        text[(r['file'], r['line'])] = body
    groups, missing = collections.defaultdict(list), 0
    for line in gzip.open(os.path.join(CARDS_DIR, 'cards.jsonl.gz'), 'rt', encoding='utf-8'):
        c = json.loads(line)
        key = (c['file'], c['line_start'])
        if key not in text:
            missing += 1
            continue
        groups[text[key]].append(c['id'])
    dup = sorted((ids for ids in groups.values() if len(ids) > 1), key=len, reverse=True)
    out = {'what': 'Cards whose statement is word for word the statement of another card, after removing the name of '
                   'the theorem and normalising white space. Made by scripts/duplicate_statements.py; no model is used.',
           'cards_compared': sum(len(v) for v in groups.values()),
           'cards_without_a_statement': missing,
           'groups_of_identical_statements': len(dup),
           'cards_in_such_groups': sum(len(g) for g in dup),
           'cards_beyond_the_first_of_each_group': sum(len(g) - 1 for g in dup),
           'largest_group': max((len(g) for g in dup), default=0),
           'groups': dup}
    json.dump(out, open(os.path.join(CARDS_DIR, 'duplicate_statements.json'), 'w', encoding='utf-8'), indent=1)
    print({k: v for k, v in out.items() if k not in ('groups', 'what')})


if __name__ == '__main__':
    main()
