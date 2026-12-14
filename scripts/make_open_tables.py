"""Open tables for readers and agents, from results that already exist. No model is used.

    results/riemann-hypothesis-alpoge-0ca81d6/tags/object_tags.csv    every object tag and how many cards carry it
    results/riemann-hypothesis-alpoge-0ca81d6/tags/library_areas.csv  every area of the base library and how many cards carry it
    results/riemann-hypothesis-alpoge-0ca81d6/tags/field_needs.csv    every need of every field profile, its best answer,
                                                                      and how many theorems answer it
    results/riemann-hypothesis-alpoge-0ca81d6/tags/use_tags.csv       every use tag: card, field, need, level, answers
    results/riemann-hypothesis-first-release/main_line.json, .md      the main line of the proof: what the main theorem
                                                                      cites, level by level
    results/riemann-hypothesis-first-release/concepts_top1000.md      the 1,000 most needed concepts with their class

Classes of concepts. A concept is a definition of the proof that the statement of another declaration needs.
    abbreviation         an `abbrev` built directly from the base library: a new name for something the base
                         library can already express
    from the base        any other definition built directly from the base library
    built on the proof   a definition that needs other concepts of the proof

Main line. Starting from the main theorem, level 1 holds the theorems its proof cites directly, level 2 the
theorems those proofs cite, and so on. The first levels are narrow and are listed by name.

Usage: called by make_agent_files.py; or  python scripts/make_open_tables.py  from the repository root.
"""
import collections
import csv
import glob
import gzip
import json
import os

CARDS_DIR = 'results/riemann-hypothesis-alpoge-0ca81d6'
FIRST_DIR = 'results/riemann-hypothesis-first-release'
ORDER = {'direct': 0, 'special_case': 1, 'tool': 2, 'background': 3}
CLASS_NAME = {'abbreviation': 'abbreviation', 'base': 'from the base library', 'own': "built on the proof's concepts"}


def concept_class(kind, statement_carry):
    if str(statement_carry) != '0':
        return 'own'
    return 'abbreviation' if kind == 'abbrev' else 'base'


def best_answer(rows):
    """Best answer for a need among use tags of level 1: both judging models answered, the weaker answer counts."""
    best = 9
    for u in rows:
        if u.get('reviewed'):
            best = min(best, ORDER.get(u['reviewed'], 9))
        elif u['level'] == 1:
            best = min(best, max(ORDER.get(a, 9) for a in u['sources'].values()))
    return {0: 'direct', 1: 'special_case', 2: 'tool'}.get(best, 'none')


def tag_tables(root, cards):
    out = os.path.join(root, CARDS_DIR, 'tags')
    os.makedirs(out, exist_ok=True)
    stats = {}
    for field, name in (('object_tags', 'object_tags.csv'), ('library_area', 'library_areas.csv')):
        count = collections.Counter(t for c in cards for t in c.get(field) or [])
        with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh)
            w.writerow([field.rstrip('s') if field == 'object_tags' else field, 'cards'])
            w.writerows(sorted(count.items(), key=lambda r: (-r[1], r[0])))
        stats[field] = len(count)
    top = collections.Counter(a for c in cards for a in {x.split('.')[0] for x in c.get('library_area') or []})
    with open(os.path.join(out, 'library_top_areas.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['top_area', 'cards'])
        w.writerows(top.most_common())
    stats['top_areas'] = top.most_common()
    # Two corrections on top of the answers of the judging models. (1) The audit of section hypotheses
    # (audit_section_hypotheses.py): a card whose theorem takes a hypothesis from an `include` that is stated with
    # a definition of the proof is not standalone, so its use tags do not count. (2) Answers that were read against
    # the Lean statement (reviewed_answers.csv); a reviewed answer replaces the answers of the models for that card.
    tied, hidden = set(), set()
    audit = os.path.join(root, CARDS_DIR, 'audit', 'section_hypotheses.csv')
    if os.path.exists(audit):
        for r in csv.DictReader(open(audit, encoding='utf-8')):
            hidden.add(r['id'])
            if r['tied_to_the_proof']:
                tied.add(r['id'])
    reviewed = {}
    path = os.path.join(root, CARDS_DIR, 'reviewed_answers.csv')
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding='utf-8')):
            reviewed[(r['field'], r['need'], r['card_id'])] = r['reviewed_answer']
    by_need, by_need_models = collections.defaultdict(list), collections.defaultdict(list)
    with open(os.path.join(out, 'use_tags.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['card_id', 'name', 'field', 'need', 'level', 'answers', 'reviewed_answer', 'section_hypothesis'])
        for c in cards:
            for u in c.get('use') or []:
                by_need_models[(u['field'], u['need'])].append(u)
                r = reviewed.get((u['field'], u['need'], c['id']), '')
                note = 'tied to the proof' if c['id'] in tied else 'included' if c['id'] in hidden else ''
                if c['id'] not in tied:
                    by_need[(u['field'], u['need'])].append({**u, 'reviewed': r} if r else u)
                w.writerow([c['id'], c['name'], u['field'], u['need'], u['level'],
                            '; '.join(f'{m}={a}' for m, a in sorted(u['sources'].items())), r, note])
    tally, tally_models, by_field = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
    with open(os.path.join(out, 'field_needs.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['field', 'need', 'area', 'profile_version', 'best_answer', 'best_answer_of_the_models', 'theorems_level_1',
                    'theorems_level_2', 'text'])
        for path in sorted(glob.glob(os.path.join(root, CARDS_DIR, 'fields', '*_profile.json'))):
            p = json.load(open(path, encoding='utf-8'))
            for n in p['needs']:
                rows = by_need.get((p['field'], n['id']), [])
                best = best_answer(rows)
                models = best_answer(by_need_models.get((p['field'], n['id']), []))
                tally[best] += 1
                tally_models[models] += 1
                by_field[p['field']][best] += 1
                w.writerow([p['field'], n['id'], n.get('area', ''), p.get('version', ''), best, models,
                            sum(u['level'] == 1 for u in rows), sum(u['level'] == 2 for u in rows), n['need']])
    stats['needs_by_best_answer'] = dict(tally)
    stats['needs_by_best_answer_of_the_models'] = dict(tally_models)
    stats['needs_by_field'] = {k: dict(v) for k, v in by_field.items()}
    stats['cards_with_included_hypothesis'] = len(hidden)
    stats['cards_with_hypothesis_tied_to_the_proof'] = len(tied)
    stats['reviewed_answers'] = len(reviewed)
    return stats


def main_line(root, listed_levels=6):
    csv.field_size_limit(10 ** 9)
    base = os.path.join(root, FIRST_DIR)
    main = json.load(open(os.path.join(base, 'version.json')))['main_results'][0]
    uses, ent, theorems = {}, {}, 0
    with gzip.open(os.path.join(base, 'proof_uses.csv.gz'), 'rt') as fh:
        r = csv.reader(fh)
        next(r)
        for row in r:
            uses[row[0]] = row[1].split()
    with gzip.open(os.path.join(base, 'entries.csv.gz'), 'rt') as fh:
        for row in csv.DictReader(fh):
            theorems += row['kind'] == 'theorem'
            ent[row['name']] = (row['module'], row['statement_carry'], row['proof_carry'], row['kind'], row['used_by'])
    level, frontier, layers = {main: 0}, [main], [[main]]
    while frontier:
        nxt = []
        for n in frontier:
            for u in uses.get(n, []):
                if u not in level:
                    level[u] = len(layers)
                    nxt.append(u)
        if nxt:
            layers.append(nxt)
        frontier = nxt
    spine = [{'level': d, 'name': n, 'module': ent[n][0], 'statement_set': ent[n][1], 'proof_set': ent[n][2],
              'cites': len(uses.get(n, []))} for d in range(listed_levels + 1) for n in layers[d]]
    folders = collections.Counter(ent[n][0].split('.')[0] for n in level)
    atlas = os.path.join(base, 'atlas')
    os.makedirs(atlas, exist_ok=True)
    stat = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
    for name, (module, sc, _, kind, _) in ent.items():
        parts = module.split('.')
        for key in {parts[0], '.'.join(parts[:2])}:
            s = stat[key]
            s[0] += 1
            if kind == 'theorem':
                s[1] += 1
                s[3] += sc == '0'
                s[4] += name in level
            else:
                s[2] += 1
    with open(os.path.join(atlas, 'folders.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['folder', 'depth', 'declarations', 'theorems', 'definitions', 'standalone_theorems', 'theorems_on_the_main_line'])
        for key, s in sorted(stat.items(), key=lambda kv: (kv[0].count('.'), -kv[1][0])):
            w.writerow([key, key.count('.') + 1] + s)
    used = sorted(((int(u or 0), n, m, pc) for n, (m, sc, pc, kind, u) in ent.items() if kind == 'theorem' and sc == '0'), reverse=True)[:500]
    with open(os.path.join(atlas, 'most_used_standalone.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['theorem', 'module', 'declarations_that_use_it', 'proof_set'])
        w.writerows([n, m, u, pc] for u, n, m, pc in used)
    data = {'main_theorem': main, 'levels': len(layers) - 1, 'theorems_on_the_main_line': len(level), 'theorems': theorems,
            'theorems_per_level': [len(x) for x in layers], 'theorems_by_top_folder': dict(folders.most_common()), 'first_levels': spine,
            'top_folders': {k: s for k, s in stat.items() if '.' not in k}, 'second_level_folders': sum('.' in k for k in stat)}
    json.dump(data, open(os.path.join(base, 'main_line.json'), 'w', encoding='utf-8'), indent=1)
    md = ['# The main line of the proof', '',
          f'Starting from the main theorem `{main}`, level 1 holds the theorems its proof cites directly, level 2 the theorems '
          f'those proofs cite, and so on. The main line has {len(layers) - 1} levels and reaches {len(level):,} of the '
          f'{theorems:,} theorems of the first release. The first levels are narrow; they are listed here by name. '
          'Statement set and proof set say how many declarations of the proof a theorem needs in order to be stated and to be proved.', '',
          '| Level | Theorem | In short (written by a model, not checked by a person) | Module | Statement set | Proof set | Theorems it cites |',
          '|---|---|---|---|---|---|---|']
    titles = {}
    described = os.path.join(base, 'main_line_descriptions.json')
    if os.path.exists(described):
        titles = {t['name']: t.get('title', '') for t in json.load(open(described, encoding='utf-8'))['theorems']}
    md += [f"| {s['level']} | `{s['name']}` | {titles.get(s['name'], '').replace('|', '/')} | `{s['module']}` | {s['statement_set']} | "
           f"{s['proof_set']} | {s['cites']} |" for s in spine]
    md += ['', 'Theorems per level, from level 0: ' + ', '.join(f'{len(x):,}' for x in layers) + '.', '',
           'Theorems on the main line by top-level folder: ' + ', '.join(f'{k} {v:,}' for k, v in folders.most_common()) + '.']
    open(os.path.join(base, 'main_line.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    return data


def concept_tables(root, k=1000):
    base = os.path.join(root, FIRST_DIR)
    total, top100, topk = collections.Counter(), collections.Counter(), collections.Counter()
    with gzip.open(os.path.join(base, 'concepts.csv.gz'), 'rt') as fh:
        for i, row in enumerate(csv.DictReader(fh)):
            c = concept_class(row['kind'], row['statement_carry'])
            total[c] += 1
            top100[c] += i < 100
            topk[c] += i < k
    rows = []
    with gzip.open(os.path.join(base, 'concept_cards.jsonl.gz'), 'rt') as fh:
        for line in fh:
            rows.append(json.loads(line))
            if len(rows) == k:
                break
    n = sum(total.values())
    out = [f'# The {k:,} most needed concepts of the proof', '',
           'A concept is a definition of the proof that the statement of another declaration needs. The map shows the vocabulary '
           'the proof is built on. Many of the most needed concepts are standard objects under a new name, so each concept has a class:', '',
           f'- **abbreviation**: an `abbrev` built directly from the base library, a new name for something the base library can '
           f'already express ({total["abbreviation"]:,} of {n:,} concepts; {top100["abbreviation"]} of the 100 most needed)',
           f'- **from the base library**: any other definition built directly from the base library ({total["base"]:,}; {top100["base"]} of the 100 most needed)',
           f'- **built on the proof\'s concepts**: a definition that needs other concepts of the proof ({total["own"]:,}; {top100["own"]} of the 100 most needed)', '',
           'One line per concept: its Lean name, its class, its kind, how many declarations need it, and a plain-language description '
           'written by a model. `concept_cards.jsonl.gz` holds the first 20,000 and `concepts.csv.gz` all of them.', '',
           '| Concept | Class | Kind | Declarations that need it | Description |', '|---|---|---|---|---|']
    for r in rows:
        gloss = ' '.join(str(r.get('gloss', '')).split()).replace('|', '/')
        out.append(f"| `{r['name']}` | {CLASS_NAME[concept_class(r['kind'], r['statement_carry'])]} | {r['kind']} | {int(r['dependents']):,} | {gloss} |")
    open(os.path.join(base, 'concepts_top1000.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return {'all': dict(total), 'top_100': dict(top100), f'top_{k}': dict(topk)}


def build(root, cards):
    return {'tags': tag_tables(root, cards), 'main_line': main_line(root), 'concepts': concept_tables(root)}


if __name__ == '__main__':
    with gzip.open(os.path.join('.', CARDS_DIR, 'cards.jsonl.gz'), 'rt') as fh:
        stats = build('.', [json.loads(line) for line in fh if line.strip()])
    stats['main_line'].pop('first_levels'); stats['tags'].pop('top_areas')
    print(json.dumps(stats, indent=1))
