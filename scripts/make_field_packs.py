"""Write one pack per applied field: everything of the catalogue that the screening connects to the field,
in a form that a person of the field or their AI agent can use directly. No model is used.

    python scripts/make_field_packs.py        (from the repository root)

A pack does not say whether a theorem is new. It returns every theorem that at least one judging model
connected to a need of the field, the strict answers and the loose ones, with what a reader needs in order
to judge it: the need, the answer of each model and the reason, the description and its check, the link to
the source line and the address of the raw file, whether the checks found the statement in the base library,
whether the proof needs only the base library and which axioms it uses, how often the proof itself uses the
theorem, and the command that takes it out. Needs with no match found are listed too. A need whose text
assumes the Riemann hypothesis is marked: its hypothesis is a main result of this artifact.

Writes fields/packs/<field>.jsonl (one record per pair of need and theorem, and one per need without a
theorem), fields/packs/README.md (how to read a pack) and fields/packs/index.json (counts).
"""
import collections, csv, gzip, json, os, re

CARDS_DIR = 'results/riemann-hypothesis-alpoge-0ca81d6'
ASSUMES_RH = re.compile(r'Riemann hypothesis|\bGRH\b', re.I)
ORDER = {'direct': 0, 'special_case': 1, 'tool': 2, 'background': 3, 'unrelated': 4}
WORDS = {'direct': 'full statement', 'special_case': 'special case', 'tool': 'lemma only', 'none': 'no match found',
         'background': 'background', 'unrelated': 'unrelated'}


def main():
    csv.field_size_limit(10 ** 9)
    version = json.load(open(os.path.join(CARDS_DIR, 'version.json')))
    cards = {}
    for line in gzip.open(os.path.join(CARDS_DIR, 'cards.jsonl.gz'), 'rt'):
        c = json.loads(line)
        if c.get('use'):
            cards[c['id']] = c
    needs = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(CARDS_DIR, 'tags', 'field_needs.csv'))):
        needs[r['field']][r['need']] = r
    reviewed = {}
    for r in csv.DictReader(open(os.path.join(CARDS_DIR, 'tags', 'use_tags.csv'))):
        if r['reviewed_answer']:
            reviewed[(r['card_id'], r['field'], r['need'])] = r['reviewed_answer']
    who = {(r['card_id'], r['field'], r['need']): r for r in csv.DictReader(open(os.path.join(CARDS_DIR, 'reviewed_answers.csv')))}
    checks = {}
    cdir = os.path.join(CARDS_DIR, 'fields', 'checks')
    for name in (os.listdir(cdir) if os.path.isdir(cdir) else []):
        if name.endswith('.csv'):
            for r in csv.DictReader(open(os.path.join(cdir, name))):
                checks[(name[:-4], r['need'])] = r
    look = {}
    lpath = os.path.join(CARDS_DIR, 'tags', 'library_lookup.csv')
    if os.path.exists(lpath):
        look = {r['card_id']: r for r in csv.DictReader(open(lpath))}
    used = {}
    gaps = os.path.join(CARDS_DIR, 'tags', 'library_gaps.csv')
    if os.path.exists(gaps):
        for r in csv.DictReader(open(gaps)):
            used[r['card_id']] = (int(r['used_by']), int(r['copies']))
    names = {}
    for f in needs:
        ppath = os.path.join(CARDS_DIR, 'fields', f + '_profile.json')
        if os.path.exists(ppath):
            names[f] = json.load(open(ppath)).get('name', f)
    commit = version.get('commit') or next(iter(cards.values()))['commit']
    raw = f'https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/{commit}/src/'
    mpath = os.path.join(CARDS_DIR, 'main_results.json')
    mr = json.load(open(mpath)) if os.path.exists(mpath) else {'main_results': [{'name': n, 'says': ''} for n in version.get('main_results', [])], 'written_by': '', 'note': ''}
    main_results = [m['name'] for m in mr['main_results']]

    by_field = collections.defaultdict(list)
    for c in cards.values():
        for u in c['use']:
            by_field[u['field']].append((c, u))
    out_dir = os.path.join(CARDS_DIR, 'fields', 'packs')
    os.makedirs(out_dir, exist_ok=True)
    counts = {}
    back = {v: k for k, v in WORDS.items()}
    route = collections.defaultdict(list)
    rpath = os.path.join('results', 'riemann-hypothesis-first-release', 'published', 'field_links.csv')
    if os.path.exists(rpath):
        for r in csv.DictReader(open(rpath)):
            r['used_by_a_main_result'] = r['used_by_a_main_result'] == 'True'
            for k in ('declarations_that_use_it', 'concepts_of_the_proof_in_its_statement'):
                r[k] = int(r[k])
            route[r['field']].append(r)
    for field in sorted(needs):
        rows, seen = [], set()
        for c, u in by_field.get(field, []):
            need = needs[field].get(u['need'])
            if need is None:
                continue
            answers = dict(u['sources'])
            rev = reviewed.get((c['id'], field, u['need']), '')
            # as on the field pages: the weaker answer of the two models, unless the theorem was read
            if rev:
                reader = who[(c['id'], field, u['need'])]['reviewer']
                best, by = rev, ('stronger models, against the Lean statement and its conditions' if ' and ' in reader.split(',')[0]
                                 else 'a stronger model, against the Lean statement' if '/' in reader.split(',')[0] else 'read against the Lean statement')
            elif u['level'] == 1:
                best, by = max(answers.values(), key=lambda a: ORDER.get(a, 9)), 'both models'
            else:
                best, by = min(answers.values(), key=lambda a: ORDER.get(a, 9)), 'one model of two'
            check = c.get('gloss_check') or {}
            rows.append({
                'field': field, 'need': u['need'], 'need_area': need['area'], 'need_text': need['text'],
                'need_assumes_riemann_hypothesis': bool(ASSUMES_RH.search(need['text'])),
                'need_precise_statement': (checks.get((field, u['need'])) or {}).get('claude-opus-5.5: precise_statement') or None,
                'answer_for_the_need': WORDS.get(need['best_answer'], need['best_answer']),
                'theorem': c['name'], 'card': c['id'],
                'relation': WORDS.get(best, best), 'relation_judged_by': by,
                'relation_of_each_model': {m: WORDS.get(a, a) for m, a in answers.items()}, 'reason': (who[(c['id'], field, u['need'])]['note'] if rev else '') or u.get('reason', ''),
                'description': c.get('gloss', ''),
                'description_faithful': check.get('faithful'), 'description_readable_without_the_proof': check.get('self_contained'),
                'link': c['link'], 'raw_file': raw + c['file'], 'line': c['line_start'],
                'in_base_library': c.get('overlap', ''), 'base_library_match': c.get('library_match') or None,
                'base_library_lookup': (lambda k: {'declaration': k['library_declaration'], 'relation_by_the_model': k['relation_by_the_model'],
                                                   'certified_by_a_compiled_proof': k['certified_by_a_compiled_proof'] == 'True',
                                                   'declaration_exists_in_current_mathlib': {'True': True, 'False': False}.get(k['declaration_exists_in_current_mathlib']),
                                                   'model': k['model']} if k and k['library_declaration'] else None)(look.get(c['id'])),
                'base_library_search': c.get('library_search', ''),
                'proof_needs_only_base_library': c.get('proof_standalone'), 'proof_axioms': c.get('proof_axioms'),
                'used_by_declarations_of_the_proof': used.get(c['id'], (None, None))[0],
                'copies_of_the_statement_in_the_proof': used.get(c['id'], (None, None))[1],
                'take_out': f"python scripts/gleaner_take.py {raw.rstrip('/')} {c['file']} {c['line_start']} --mathlib <mathlib>"
                if c.get('proof_standalone') else None,
            })
            seen.add(u['need'])
        rows.sort(key=lambda r: (r['need'], r['relation_judged_by'] == 'one model of two', ORDER.get(back.get(r['relation']), 9), r['theorem']))
        for nid, need in needs[field].items():
            if nid not in seen:
                rows.append({'field': field, 'need': nid, 'need_area': need['area'], 'need_text': need['text'],
                             'need_assumes_riemann_hypothesis': bool(ASSUMES_RH.search(need['text'])),
                             'answer_for_the_need': WORDS.get(need['best_answer'], need['best_answer']), 'theorem': None})
        loose = {}
        for r in rows:
            if r['theorem'] is None:
                continue
            answers = [back[a] for a in ([r['relation']] if r['relation_judged_by'] not in ('both models', 'one model of two')
                                         else r['relation_of_each_model'].values()) if back.get(a) in ('direct', 'special_case', 'tool')]
            for a in answers:
                if ORDER[a] < ORDER.get(loose.get(r['need'], 'none'), 9):
                    loose[r['need']] = a
        overview, order = {}, []
        for r in rows:
            if r['need'] not in overview:
                order.append(r['need'])
                overview[r['need']] = {'need': r['need'], 'area': r['need_area'], 'text': r['need_text'], 'answer': r['answer_for_the_need'],
                                       'answer_if_one_model_is_enough': WORDS[loose.get(r['need'], 'none')],
                                       'check_of_the_sentence': (lambda k: {'flagged_by': k['flagged_by'], 'verdicts': {m: k[m + ': verdict'] for m in ('claude-opus-5.5', 'gpt-6.2-sol')},
                                                                            'problem': k['claude-opus-5.5: problem'], 'precise_statement': k['claude-opus-5.5: precise_statement']}
                                                                 if k else None)(checks.get((field, r['need']))),
                                       'assumes_riemann_hypothesis': r['need_assumes_riemann_hypothesis'], 'theorems': 0}
            overview[r['need']]['theorems'] += r['theorem'] is not None
        two = {'both_models_or_read_against_the_statement': dict(collections.Counter(o['answer'] for o in overview.values())),
               'one_model_is_enough': dict(collections.Counter(o['answer_if_one_model_is_enough'] for o in overview.values()))}
        links = route.get(field, [])
        with open(os.path.join(out_dir, field + '.route.jsonl'), 'w') as fh:
            for r in links:
                fh.write(json.dumps(r, ensure_ascii=False) + '\n')
        strong = [r for r in links if r['named_by'] == 'both models']
        on_route = {'what': 'Units of the route of the proof (published results it relies on, theorems of its main line, definitions it introduces) that the field uses (result) or '
                    'whose objects the field works with (theory). Named by two models from a title and a description that a model wrote; '
                    'whether the formal statement matches the published result is for a reader of the literature to judge. All links, also '
                    'those that one model named, are in ' + field + '.route.jsonl.',
                    'named_by_both_models': {'result': sum(1 for r in strong if r['use'] == 'result'), 'theory': sum(1 for r in strong if r['use'] == 'theory')},
                    'named_by_one_model_of_two': len(links) - len(strong),
                    'results': [{k: r[k] for k in ('kind', 'title', 'named_after', 'use', 'how', 'status', 'in_the_proof', 'theorem_of_the_proof', 'used_by_a_main_result',
                                                    'concepts_of_the_proof_in_its_statement', 'link')} for r in strong]}
        json.dump({'field': field, 'name': names.get(field, field), 'main_results_of_the_artifact': mr['main_results'],
                   'on_the_route_of_the_proof': on_route,
                   'needs_by_best_answer': two,
                   'how_to_read_the_counts': 'The first count takes the weaker answer of the two judging models, and the reading where a '
                   'theorem was read against its Lean statement; quote this one. The second counts a need as soon as one model saw the relation.',
                   'needs': [overview[n] for n in sorted(order)]},
                  open(os.path.join(out_dir, field + '.needs.json'), 'w'), indent=1, ensure_ascii=False)
        with open(os.path.join(out_dir, field + '.jsonl'), 'w') as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + '\n')
        th = [r for r in rows if r['theorem']]
        counts[field] = {
            'name': names.get(field, field), 'needs': len(needs[field]), 'records': len(rows), 'theorems': len({r['card'] for r in th}),
            'by_relation': dict(collections.Counter(r['relation'] + (' (one model of two)' if r['relation_judged_by'] == 'one model of two' else '') for r in th)),
            'needs_by_best_answer': two, 'on_the_route_of_the_proof': on_route['named_by_both_models'],
            'theorems_not_found_in_base_library': len({r['card'] for r in th if r['in_base_library'] == 'not found by checks'}),
            'theorems_whose_proof_needs_only_base_library': len({r['card'] for r in th if r['proof_needs_only_base_library']}),
            'needs_that_assume_the_riemann_hypothesis': sorted({r['need'] for r in rows if r['need_assumes_riemann_hypothesis']}),
            'bytes': os.path.getsize(os.path.join(out_dir, field + '.jsonl')),
        }
    json.dump({'artifact': version.get('repository', ''), 'commit': commit, 'main_results': mr['main_results'], 'fields': counts},
              open(os.path.join(out_dir, 'index.json'), 'w'), indent=1, ensure_ascii=False)
    main_block = '\n'.join(f"- `{m['name']}`: {m['says']}" for m in mr['main_results'])
    main_note, main_by = mr.get('note', ''), mr.get('written_by', '')
    base_commit = version.get('base_commit', '<the commit in version.json>')
    readme = f'''# Field packs: everything the screening connects to a field

One file per field, for a person of the field or their AI agent. A pack is a first screening, and it leaves the
judgement to you: it does not say whether a theorem is new or matters. It returns every theorem of the catalogue that
at least one of two judging models connected to a mathematical fact the field relies on (a need), the strict answers
and the loose ones, together with what you need to judge it yourself.

A pack covers what the screening reached. The needs were drafted and reviewed by models, and a theorem relevant to a
fact that is not on the list is not in the pack. The whole catalogue
(81,025 theorems) stays searchable: `scripts/gleaner_query.py search "<words>"`, or the MCP server `scripts/gleaner_mcp.py`
for an agent, which can run its own queries with its own knowledge of the field.

## Start with two small files

`<field>.needs.json` is the overview of a field: the main results of the artifact in plain language, and every need
with its best answer and the number of theorems. It gives the counts two ways: with both judging models agreeing
(or a reading of the Lean statement), which is the count to quote, and with one model being enough. Read it first. `<field>.jsonl` holds the records.

## Two screenings

A pack holds the results of two screenings, and they answer different questions.

From the field to the proof (`<field>.jsonl`): for each fact the field relies on, is there a theorem that states it and
that can be stated with the base library alone? These theorems can be read and taken out on their own. Most are textbook facts.

From the proof to the field (`<field>.route.jsonl`): which of the published results that the proof relies on does the
field use? The proof states 460 such results as named propositions, and they are where the proof does its own
mathematics. Stating is not proving: for 190 of the 460 the proof holds a theorem with exactly that statement, for 207
a theorem that derives the result from hypotheses, and 63 are only stated; `status` says which. Each record gives the title and description
(written by a model), `status` (`proved in the proof`, `derived from hypotheses, not proved outright` or `stated only`), `use` (`result`: the field uses the result itself; `theory`: the field works with the objects it
is about), how each model says the field uses it, whether the proof holds a theorem with this statement, whether a main
result uses it, how many definitions of the proof its statement needs, and the link. Two models answered; `named_by`
says whether both named the field. These statements carry definitions of the proof, so they cannot be taken out alone;
the record tells you where to start reading. Whether the formal statement matches the published result is for a reader
of the literature to judge.

## The main results of the artifact

{main_block}

{main_note} Written by: {main_by}.

A need with `need_assumes_riemann_hypothesis` true is a fact that the literature of the field states under the Riemann
hypothesis or its generalisation. Its hypothesis is among the main results above. The consequence itself is proved in
the artifact only if a record of that need has the relation `full statement`.

## One record

Each line of `<field>.jsonl` is one pair of a need and a theorem. A need with no theorem has one line with `theorem` null.

| Key | Meaning | Who gives it |
|---|---|---|
| `need`, `need_area`, `need_text` | the fact the field relies on, in the words of the field | drafted by a model, reviewed by a second |
| `need_assumes_riemann_hypothesis` | the text of the need assumes the Riemann hypothesis or its generalisation; see the section above | a pattern on the text |
| `answer_for_the_need` | best answer over all theorems: full statement, special case, lemma only, no match found | two models; a full statement was read against the Lean statement |
| `need_precise_statement`, and `check_of_the_sentence` in `<field>.needs.json` | two stronger models checked whether the sentence of the need is a correct and complete theorem as written; where both found a problem, the precise statement that one of them proposed. A sentence written to search with can leave out a hypothesis; a theorem was compared with the precise statement where there is one | Claude Opus 5.5 and GPT-6.2 Sol |
| `relation`, `relation_judged_by`, `relation_of_each_model`, `reason` | how this theorem relates to the need, and who said so. With `both models` it is the weaker of the two answers; with `one model of two` only one model saw a relation, and the record is kept so that nothing the screening touched is withheld | two small models; `stronger models, against the Lean statement and its conditions` for every full statement and special case: two stronger models of different vendors judged the pair with the Lean statement and the conditions that its file declares earlier in front of them, and a third where they differed; `a stronger model, against the Lean statement` where one stronger model turned down a pair that only one small model had accepted, or whose need was restated; `read against the Lean statement` for a review of a sample or an earlier reading. `reason` is the reason of the judgement that counts |
| `description`, `description_faithful`, `description_readable_without_the_proof` | what the theorem says in plain language, and the check of that description | a model (GPT-6.2 Sol), which saw the statement with the conditions that the file declares before it; a model of another vendor (Claude Haiku 5.5) |
| `link`, `raw_file`, `line` | the source line on GitHub, and the address of the raw Lean file: read the statement there before relying on the description | computed |
| `base_library_lookup` | for theorems that answer a need in full or as a special case: the declaration of Mathlib that a stronger model named for the fact, how the model says the two relate (`same`, `library_is_more_general`, `library_is_a_special_case`), whether a short proof of the theorem from that declaration compiled (then the relation is certified), and whether the declaration exists in Mathlib on the day of the check | GPT-6.2 Sol; the Lean compiler; a search of current Mathlib |
| `in_base_library`, `base_library_match`, `base_library_search` | whether library search or one step of automation proves the statement from Mathlib (`not found by checks` is not `absent`), a certified match if a deeper lookup found one, and a ready search of Mathlib by the objects of the statement | the Lean compiler |
| `proof_needs_only_base_library`, `proof_axioms`, `take_out` | whether the theorem compiles with its own proof on Mathlib alone, the axioms Lean reports, and the command that writes it out of your copy of the proof | the Lean compiler |
| `used_by_declarations_of_the_proof`, `copies_of_the_statement_in_the_proof` | how many declarations of the first release use the theorem, and how many cards state it word for word; null when the checks found the statement in the base library or the card could not be matched | computed |

## Taking a theorem into your own Lean project

`take_out` is the command for a record whose proof needs only the base library. It runs on your own copies:

```bash
# 1. get the Gleaner repository (the code repository that this dataset belongs to); scripts/gleaner_take.py is there
# 2. get the base library at the commit of this catalogue
git clone https://github.com/leanprover-community/mathlib4 && git -C mathlib4 checkout {base_commit} && (cd mathlib4 && lake exe cache get)
# 3. in the Gleaner repository:
python scripts/gleaner_take.py {raw.rstrip('/')} <file> <line> --mathlib ../mathlib4 --out Taken.lean
```

The script writes `Taken.lean`: the theorem with its own proof, importing Mathlib alone, and says whether it compiles.
Given the address of the source as above, the script fetches the one file it needs, so step 2 needs only the base
library; a folder with your own copy of the proof works too. On a sample of 300 such theorems, all the files it
wrote compile. To only read a statement: `python scripts/gleaner_query.py statement <theorem>`. The proof was published without a licence, so
what you may do with the text you take out is for its authors to say.

## Judging what is new

The pack gives signals, not a verdict. A theorem that the checks did not find in the base library, that the proof
itself uses often, and whose need has a full statement is a good place to start. To judge it, read the Lean statement
at `raw_file`, line `line`. This dataset holds no source text, because the proof has no licence.

For an agent, a prompt that works from one pack: "Here is `<field>.jsonl` and this README. For each need, say which
theorems state the fact in full, whether the fact is in the standard literature of the field, and whether this formal
version is more general or more special than the textbook one. Fetch `raw_file` and read the statement at `line`
before you rely on `description`. List separately the needs with `need_assumes_riemann_hypothesis` true."

Counts for every field are in `index.json`.
'''
    open(os.path.join(out_dir, 'README.md'), 'w').write(readme)
    for f in ('cryptography', 'control'):
        print(f, counts[f])
    print('fields', len(counts), 'records', sum(c['records'] for c in counts.values()), 'bytes', sum(c['bytes'] for c in counts.values()))


if __name__ == '__main__':
    main()
