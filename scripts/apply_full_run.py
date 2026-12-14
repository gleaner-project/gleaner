"""Apply the results of the full run to the card files.

    python scripts/apply_full_run.py <folder>

<folder> holds what the full run produced:
    overlap/overlap_*.csv    output of overlap_check.py, one row per card
    proof/proof_*.csv        output of proof_check.py, one row per card
    card_checks.jsonl        output of `describe.py check` for the cards
    concept_glosses.jsonl    output of `describe.py write` for the most needed concepts
    concept_checks.jsonl     output of `describe.py check` for those descriptions
    concepts.txt             the names of those concepts, most needed first, one per line
    lookup_result.json       output of lookup_compile.py: cards for which a short proof from a base-library
                             declaration compiles (optional)
    axioms/axioms_*.csv      output of proof_check.py with GLEANER_AXIOMS=1, run on the cards whose proof compiled,
                             each chunk with only the files that hold such a card (optional)

It rewrites cards.jsonl.gz of the consolidated version (fields overlap, closed_by, library_lemmas,
check_note, checks_run, proof_standalone, proof_axioms, gloss_check, library_match) and concept_cards.jsonl.gz of the first
release, and writes full_run.json, the counts of the run, next to the cards.
"""
import collections
import csv
import glob
import gzip
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS_DIR = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6')
FIRST_DIR = os.path.join(ROOT, 'results', 'riemann-hypothesis-first-release')


def rows(pattern):
    csv.field_size_limit(10 ** 9)
    out = {}
    for path in sorted(glob.glob(pattern)):
        for r in csv.DictReader(open(path)):
            out[f"{r['file']}:{r['line']}"] = r
    return out


def lines(path):
    return [json.loads(l) for l in open(path)] if os.path.exists(path) else []


def main(folder):
    overlap, proof = rows(os.path.join(folder, 'overlap', 'overlap_*.csv')), rows(os.path.join(folder, 'proof', 'proof_*.csv'))
    axioms = rows(os.path.join(folder, 'axioms', 'axioms_*.csv'))
    ax = collections.Counter()
    checks = {c['id']: c for c in lines(os.path.join(folder, 'card_checks.jsonl'))}
    lookup = os.path.join(folder, 'lookup_result.json')
    match = {o['id']: o for o in json.load(open(lookup))['cards'] if o['proof_compiles']} if os.path.exists(lookup) else {}
    path = os.path.join(CARDS_DIR, 'cards.jsonl.gz')
    cards = [json.loads(l) for l in gzip.open(path, 'rt')]
    n = collections.Counter(); cross = collections.Counter(); by = collections.Counter(); use = collections.Counter(); allc = collections.Counter()
    for c in cards:
        k = f"{c['file']}:{c['line_start']}"
        for field in ('closed_by', 'library_lemmas', 'overlap', 'checks_run', 'check_note', 'proof_standalone', 'proof_axioms', 'library_match'):
            c.pop(field, None)
        run = []
        if k in overlap:
            r = overlap[k]
            c['closed_by'] = r['closed_by']
            c['library_lemmas'] = r.get('library_lemmas', '').split()
            c['overlap'] = 'in library' if r['closed_by'] == 'exact?' else 'trivial' if r['closed_by'] else 'not found by checks'
            if r.get('error') and not r['closed_by']:
                c['check_note'] = r['error']
            run += ['library search', 'one step of automation']
            n['overlap: ' + c['overlap']] += 1; by[r['closed_by'] or 'nothing'] += 1
        else:
            n['overlap: no result'] += 1
        if k in proof:
            c['proof_standalone'] = proof[k]['proof'] == 'compiles'
            run.append('proof put back')
            if c['proof_standalone'] and k in axioms:
                # The second run kept only the files that hold a card whose proof compiled, and asked Lean for the axioms.
                run.append('axioms of the proof')
                reported = axioms[k].get('axioms', '')
                if axioms[k]['proof'] != 'compiles':
                    c['proof_standalone'] = False
                    ax['no longer compiles without the other files of its batch'] += 1
                elif reported and reported != 'unresolved':
                    found = [] if reported == 'none' else sorted({'Classical.choice' if a == 'choice' else a for a in reported.split()})
                    c['proof_axioms'] = found
                    standard = set(found) <= {'propext', 'Classical.choice', 'Quot.sound'}
                    ax['no axiom' if not found else 'standard axioms only' if standard else 'other axioms'] += 1
                else:
                    ax['not reported'] += 1
            n['proof: compiles' if c['proof_standalone'] else 'proof: fails'] += 1
        else:
            n['proof: no result'] += 1
        if run:
            c['checks_run'] = run
        cross[(c.get('overlap', 'no result'), {True: 'compiles', False: 'fails', None: 'no result'}[c.get('proof_standalone')])] += 1
        if c['id'] in checks:
            c['gloss_check'] = dict(checks[c['id']]['check'], model=checks[c['id']].get('model'))
            g = c['gloss_check']; allc['checked'] += 1; allc['faithful'] += bool(g.get('faithful'))
            allc['self-contained'] += bool(g.get('self_contained')); allc['both'] += bool(g.get('faithful') and g.get('self_contained'))
        if c['id'] in match:
            c['library_match'] = {'declaration': match[c['id']]['library_name'], 'relation': match[c['id']]['relation'],
                                  'certified_by': 'a short proof of the statement from the base library compiles'}
            n['library match certified by a short proof'] += 1
        if c.get('use'):
            g = c.get('gloss_check')
            use['with a use tag'] += 1
            if g:
                use['checked'] += 1
                use['faithful'] += bool(g.get('faithful')); use['self-contained'] += bool(g.get('self_contained'))
                use['both'] += bool(g.get('faithful') and g.get('self_contained'))
    with gzip.open(path, 'wt') as out:
        for c in cards:
            out.write(json.dumps(c, ensure_ascii=False) + '\n')

    names = [l.strip() for l in open(os.path.join(folder, 'concepts.txt')) if l.strip()]
    gloss = {g['id']: g for g in lines(os.path.join(folder, 'concept_glosses.jsonl'))}
    check = {g['id']: g for g in lines(os.path.join(folder, 'concept_checks.jsonl'))}
    meta = {}
    with gzip.open(os.path.join(FIRST_DIR, 'concepts.csv.gz'), 'rt') as fh:
        for r in csv.DictReader(fh):
            meta[r['name']] = r
    con = collections.Counter(); classes = collections.defaultdict(collections.Counter)
    with gzip.open(os.path.join(FIRST_DIR, 'concept_cards.jsonl.gz'), 'wt') as out:
        for name in names:
            r = meta[name]
            card = {'artifact': 'rh-first-release', 'name': name, 'kind': r['kind'], 'module': r['module'],
                    'line_start': int(r['start_line']), 'dependents': int(r['dependents']),
                    'statement_carry': int(r['statement_carry']), 'used_by_main': int(r['used_by_main'])}
            kind = 'built on the base library alone' if card['statement_carry'] == 0 else 'needs other concepts of the proof'
            con['concepts'] += 1; classes[kind]['concepts'] += 1
            if name in gloss:
                card['gloss'] = gloss[name]['gloss']; card['gloss_model'] = gloss[name].get('model')
                con['described'] += 1
            if name in check and name in gloss:
                g = check[name]['check']
                card['gloss_check'] = dict(g, model=check[name].get('model'))
                both = bool(g.get('faithful') and g.get('self_contained'))
                for c2 in (con, classes[kind]):
                    c2['checked'] += 1; c2['faithful'] += bool(g.get('faithful'))
                    c2['self-contained'] += bool(g.get('self_contained')); c2['both'] += both
            out.write(json.dumps(card, ensure_ascii=False) + '\n')

    summary = {'cards': len(cards), 'cards_counts': dict(n), 'proof_axioms': dict(ax), 'closed_by': dict(by),
               'overlap_by_proof': {f'{a} | {b}': v for (a, b), v in sorted(cross.items())},
               'cards_description_check': dict(allc), 'cards_with_use_tag_description_check': dict(use),
               'concept_cards': dict(con), 'concept_cards_by_class': {k: dict(v) for k, v in classes.items()},
               'description_check_model': sorted({c.get('model') for c in list(checks.values()) + list(check.values()) if c.get('model')})}
    json.dump(summary, open(os.path.join(CARDS_DIR, 'full_run.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main(sys.argv[1])
