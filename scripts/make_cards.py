"""Write the card file of a catalogue (step 5, index): one JSON line per entry.

This version builds cards for the standalone theorem statements of a source-only run.
Inputs are the files the earlier steps wrote; every input except the statements is optional,
and a field whose layer was not run is absent from the card.

Usage:
    python make_cards.py <version.json> <statements.jsonl> <out cards.jsonl>
        [--glosses FILE] [--checks FILE] [--overlap CSV ...] [--tags FILE] [--uses FILE]
        [--link-prefix URL] [--gloss-model NAME] [--with-statements]

    statements.jsonl   {"file", "line", "name", "statement", "constants"} per line
                       (run_on_modal.py export); constants are `name@module` tokens
    --glosses          {"file", "line", "gloss"} per line, or {"id", "gloss"} (describe.py)
    --checks           {"id", "check"} per line (describe.py check)
    --overlap          output files of overlap_check.py
    --tags             output of tag_fields.py
    --uses             output of field_bridge.py judge: {"id", "use": [...]} per line
    --link-prefix      URL of the source tree at the commit; file and line are appended
    --with-statements  include the statement text; only when the licence of the artifact allows it

Object tags: the base-library constants of the statement, without structural ones, and of
those the 6 that occur in the fewest entries. Library area: the top-level folders of the base
library that hold at least 20% of the kept constants.
"""
import argparse
import collections
import csv
import json
import re
import urllib.parse

# Constants that say nothing about the subject of a statement: instances, coercions,
# projections, logical connectives, arithmetic operators, order and set notation.
STRUCTURAL = re.compile(
    r"(^|\.)(inst[A-Z_]|to[A-Z]|of[A-Z]\w*$)|^(inst|Eq|And|Or|Not|Iff|Exists|True|False|Ne|HEq|OfNat|OfScientific)\b"
    r"|^H?(Add|Mul|Sub|Div|Pow|Neg|SMul|VAdd|Mod|Append)\.|^(LE|LT|GE|GT|Membership|Zero|One|Inv|Dvd|Insert|Singleton"
    r"|EmptyCollection|Union|Inter|SDiff|HasSubset|HasSSubset|Top|Bot|Min|Max|Sup|Inf|Nonempty|Decidable|DecidableEq"
    r"|outParam|optParam|autoParam|Function\.comp|id|Prod|Sigma|Subtype|Unit|PUnit|Sort|Type)\b")


def lines(path):
    with open(path) as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def library_fields(modules, base):
    """Library area and suggested home of a statement, from the modules that define its object tags.
    The area is the folder two levels below the base library, such as `Algebra.Ring`; areas that
    hold at least a fifth of the tags are kept, and the largest one when none does. The suggested
    home is the module that defines most of the tags."""
    inside = [m for m in modules if m.startswith(base + '.')]
    area = collections.Counter('.'.join(m.split('.')[1:3]) for m in inside)
    areas = [a for a, k in area.most_common() if k >= 0.2 * len(modules)] or [a for a, _ in area.most_common(1)]
    home = collections.Counter(inside).most_common(1)
    return areas, (home[0][0] if home else '')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('version'); ap.add_argument('statements'); ap.add_argument('out')
    ap.add_argument('--glosses'); ap.add_argument('--checks'); ap.add_argument('--overlap', nargs='*', default=[])
    ap.add_argument('--tags'); ap.add_argument('--uses'); ap.add_argument('--link-prefix', default='')
    ap.add_argument('--with-statements', action='store_true')
    ap.add_argument('--gloss-model', help='name of the model that wrote the glosses, when the gloss file does not say')
    ap.add_argument('--search-prefix', default='https://loogle.lean-lang.org/?q=',
                    help='search of the base library by constants; the object tags are appended as one query')
    args = ap.parse_args()
    version = json.load(open(args.version))
    docs = list(lines(args.statements))
    key = lambda d: f"{d['file']}:{d['line']}"

    gloss, gloss_model = {}, {}
    if args.glosses:
        for g in lines(args.glosses):
            k = g.get('id') or key(g)
            gloss[k] = g['gloss']; gloss_model[k] = g.get('model') or args.gloss_model
    checks = {c['id']: c for c in lines(args.checks)} if args.checks else {}
    overlap = {}
    for path in args.overlap:
        for r in csv.DictReader(open(path)):
            overlap[f"{r['file']}:{r['line']}"] = r
    tags = {t['id']: t for t in lines(args.tags)} if args.tags else {}
    uses = {u['id']: u['use'] for u in lines(args.uses)} if args.uses else {}

    kept, where, count = [], [], collections.Counter()
    for d in docs:
        pairs = [tok.rsplit('@', 1) for tok in d.get('constants', '').split() if '@' in tok]
        pairs = [(c, m) for c, m in pairs if not STRUCTURAL.search(c)]
        kept.append(sorted({c for c, _ in pairs})); where.append(dict(pairs))
        count.update(set(kept[-1]))

    n_fields = collections.Counter()
    with open(args.out, 'w') as out:
        for d, constants, modules in zip(docs, kept, where):
            k = key(d)
            card = {'id': f"{version['artifact']}:{k}", 'artifact': version['artifact'], 'commit': version['commit'],
                    'name': d['name'], 'kind': 'theorem', 'file': d['file'], 'line_start': d['line'],
                    'statement_carry': 0}
            if args.link_prefix:
                card['link'] = f"{args.link_prefix.rstrip('/')}/{d['file']}#L{d['line']}"
            if constants:
                card['object_tags'] = sorted(constants, key=lambda c: (count[c], c))[:6]
                card['library_area'], home = library_fields([modules[c] for c in constants], version.get('base_library', 'Mathlib'))
                if home:
                    card['suggested_home'] = home
                if args.search_prefix:
                    card['library_search'] = args.search_prefix + urllib.parse.quote(', '.join(card['object_tags']))
            if k in gloss:
                card['gloss'] = gloss[k]
                if gloss_model.get(k):
                    card['gloss_model'] = gloss_model[k]
            if k in checks:
                card['gloss_check'] = dict(checks[k]['check'], model=checks[k].get('model'))
            if k in overlap:
                r = overlap[k]
                card['closed_by'] = r['closed_by']
                card['library_lemmas'] = r.get('library_lemmas', '').split()
                card['overlap'] = ('in library' if r['closed_by'] == 'exact?' else 'trivial' if r['closed_by']
                                   else 'not found by checks')
                card['checks_run'] = ['library search', 'one step of automation']
            if k in tags:
                card['field'] = tags[k]['field']; card['use'] = tags[k]['use']
            if k in uses:
                card['use'] = card.get('use', []) + uses[k]
            if args.with_statements:
                card['statement'] = d['statement']
            n_fields.update(card.keys())
            out.write(json.dumps(card, ensure_ascii=False) + '\n')
    print(len(docs), 'cards written to', args.out)
    print('cards holding each field:', dict(n_fields.most_common()))


if __name__ == '__main__':
    main()
