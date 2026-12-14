"""List the theorems that the checks did not find in the base library, most used first. No model is used.

    python scripts/make_library_gaps.py        (from the repository root)

A card is on the list when library search and one step of automation did not find its statement in the
base library and no deeper lookup certified it. The list is ordered by how often the proof itself uses
the theorem: the number of declarations of the first release that refer to it. A fact that an AI system
needed hundreds of times on its way, and that the base library does not seem to have, is a candidate
for the base library whatever one thinks of the main result.
The list is of candidates: the checks are a lower bound on what the base library has.

The use counts come from the first release (entries.csv.gz); the cards are of the consolidated version.
A card is matched to a theorem of the first release by its name and, when several theorems share the
name, by the longest common part of the folder path; a card that cannot be matched has no count.
With the statements file (environment variable GLEANER_STATEMENTS, one JSON object per line with file,
line and statement) cards with the same statement are grouped: the count of a group is the sum over
its copies, and only the most used copy is listed.

Writes tags/library_gaps.csv (every matched card that is on the list) and library_gaps.md (the first 300).
"""
import collections, csv, gzip, json, os, re

CARDS_DIR = 'results/riemann-hypothesis-alpoge-0ca81d6'
FIRST_DIR = 'results/riemann-hypothesis-first-release'


def main():
    csv.field_size_limit(10 ** 9)
    cards = [json.loads(l) for l in gzip.open(os.path.join(CARDS_DIR, 'cards.jsonl.gz'), 'rt')]
    by_short = collections.defaultdict(list)
    with gzip.open(os.path.join(FIRST_DIR, 'entries.csv.gz'), 'rt') as fh:
        for r in csv.DictReader(fh):
            if r['kind'] == 'theorem' and r['statement_carry'] == '0':
                by_short[r['name'].split('.')[-1]].append(r)
    matched = {}
    how = collections.Counter()
    for c in cards:
        name = c['name'].replace('_root_.', '')
        cand = [r for r in by_short.get(name.split('.')[-1], []) if r['name'] == name or r['name'].endswith('.' + name)]
        if len({r['name'] for r in cand}) > 1:
            parts = c['file'][:-5].split('/')
            def common(r):
                n = 0
                for a, b in zip(r['module'].split('.'), parts):
                    if a != b:
                        break
                    n += 1
                return n
            best = max(common(r) for r in cand)
            cand = [r for r in cand if common(r) == best] if best > 1 else []
        if len({r['name'] for r in cand}) == 1:
            matched[c['id']] = cand[0]; how['matched'] += 1
        else:
            how['not matched'] += 1
    group = {}
    path = os.environ.get('GLEANER_STATEMENTS')
    if path and os.path.exists(path):
        text = {}
        for l in open(path):
            r = json.loads(l)
            body = re.sub(r'\s+', ' ', re.sub(r'^\s*(?:theorem|lemma)\s+\S+', '', r['statement'], count=1)).strip()
            text[(r['file'], r['line'])] = body
        for c in cards:
            group[c['id']] = text.get((c['file'], c['line_start']), c['id'])
    rows = collections.defaultdict(list)
    for c in cards:
        if c.get('overlap') != 'not found by checks' or c.get('library_match') or c['id'] not in matched:
            continue
        rows[group.get(c['id'], c['id'])].append(c)
    out = []
    for g, members in rows.items():
        members.sort(key=lambda c: -int(matched[c['id']]['used_by']))
        c = members[0]; m = matched[c['id']]
        out.append({'used_by': sum(int(matched[x['id']]['used_by']) for x in members), 'copies': len(members),
                    'used_by_main': m['used_by_main'], 'name': c['name'], 'first_release_name': m['name'], 'card_id': c['id'],
                    'link': c['link'], 'library_area': ' '.join(c.get('library_area') or []),
                    'proof_standalone': c.get('proof_standalone'), 'proof_axioms': ' '.join(c.get('proof_axioms') or []) if c.get('proof_axioms') is not None else '',
                    'description_faithful': (c.get('gloss_check') or {}).get('faithful'),
                    'fields': ' '.join(sorted({u['field'] for u in c.get('use') or []})), 'description': c.get('gloss', '')})
    out.sort(key=lambda r: (-r['used_by'], r['name']))
    os.makedirs(os.path.join(CARDS_DIR, 'tags'), exist_ok=True)
    with open(os.path.join(CARDS_DIR, 'tags', 'library_gaps.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    top = out[:300]
    lines = ['# Not found in the base library: the theorems the proof uses most', '',
             'Standalone theorems of the proof whose statement library search and one step of automation did not find in the base library, '
             'ordered by the number of declarations of the first release that use them. The check is a lower bound on what the base library '
             'has: a fact stated in another form is not found, so look before you port. Descriptions were written by a model; '
             '`faithful` is the verdict of a second model. `proof alone` says whether the theorem compiles with its own proof '
             'against the base library. The full list is `tags/library_gaps.csv`.', '',
             f'Cards on the list: {len(out):,} (cards with the same statement count once). Shown here: the first {len(top)}.', '',
             '| Used by | Copies | Theorem | Area of the base library | Proof alone | What it says (model, faithful: second model) |', '|---|---|---|---|---|---|']
    for r in top:
        d = r['description'].replace('|', '\\|').replace('\n', ' ')
        lines.append(f"| {r['used_by']:,} | {r['copies']} | [`{r['name']}`]({r['link']}) | {r['library_area']} | "
                     f"{'yes' if r['proof_standalone'] else 'no'} | {d} (faithful: {'yes' if r['description_faithful'] else 'no'}) |")
    open(os.path.join(CARDS_DIR, 'library_gaps.md'), 'w').write('\n'.join(lines) + '\n')
    used = [r['used_by'] for r in out]
    print(dict(how), 'on the list', len(out), 'used by 100 or more', sum(u >= 100 for u in used), '10 or more', sum(u >= 10 for u in used),
          '2 or more', sum(u >= 2 for u in used), 'with copies', sum(r['copies'] > 1 for r in out))
    for r in top[:25]:
        print(r['used_by'], r['copies'], r['name'], '|', r['library_area'], '|', r['proof_standalone'], '|', r['description'][:150])


if __name__ == '__main__':
    main()
