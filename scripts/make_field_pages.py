"""Write the page of every applied field and the index of the fields, from the field packs. No model is used.

    python scripts/make_field_packs.py && python scripts/make_field_pages.py        (from the repository root)

Reads fields/packs/<field>.needs.json and <field>.jsonl (written by make_field_packs.py). Writes fields/<field>.md
and fields/README.md. A page starts with the answer in one paragraph, the counts two ways, how to use the page,
what the main results of the proof mean for the field, and a table of the facts with a full statement or a
special case. The list of every need follows.
"""
import collections
import csv
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'results', 'riemann-hypothesis-alpoge-0ca81d6')
PACKS = os.path.join(BASE, 'fields', 'packs')
HF_NEW = 'https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new'
GH = 'https://github.com/gleaner-project/gleaner/issues/new'
RANK = {'full statement': 0, 'special case': 1, 'lemma only': 2, 'no match found': 3}
A = {'full statement': 'a full statement', 'special case': 'a special case', 'lemma only': 'only a lemma that a proof of it could use',
     'no match found': 'no match found'}
MARK = {'in library': 'in the base library', 'trivial': 'one step from the base library',
        'not found by checks': 'not found in the base library by the checks'}


REL = {'same': 'the same fact', 'library_is_more_general': 'a more general fact', 'library_is_a_special_case': 'a special case of it'}


def library(r):
    k = r.get('base_library_lookup')
    if k and k['certified_by_a_compiled_proof']:
        return f"in the base library: follows in a few lines from `{k['declaration']}` (a proof compiled)"
    if k and k['declaration_exists_in_current_mathlib']:
        return (MARK.get(r.get('in_base_library'), 'not checked') + f"; a model names `{k['declaration']}` in Mathlib as {REL.get(k['relation_by_the_model'], 'related')} (not certified)")
    m = r.get('base_library_match')
    if m:
        d = m.get('declaration') if isinstance(m, dict) else None
        return 'in the base library: follows from ' + (f'`{d}`' if d else 'its declarations') + ' in a few lines'
    return MARK.get(r.get('in_base_library'), 'not checked')


def page(field):
    o = json.load(open(os.path.join(PACKS, field + '.needs.json'), encoding='utf-8'))
    rows = [json.loads(l) for l in open(os.path.join(PACKS, field + '.jsonl'), encoding='utf-8')]
    strict = collections.Counter(n['answer'] for n in o['needs'])
    loose = collections.Counter(n['answer_if_one_model_is_enough'] for n in o['needs'])
    n = len(o['needs'])
    checks = {}
    cpath = os.path.join(BASE, 'fields', 'checks', field + '.csv')
    if os.path.exists(cpath):
        checks = {r['need']: r for r in csv.DictReader(open(cpath, encoding='utf-8'))}
    reviews = collections.defaultdict(list)
    rpath = os.path.join(BASE, 'fields', 'reviews.csv')
    if os.path.exists(rpath):
        for r in csv.DictReader(open(rpath, encoding='utf-8')):
            if r['field'] == field:
                reviews[(r['kind'], r['unit'])].append(r)
    by_need = collections.defaultdict(list)
    for r in rows:
        if r['theorem']:
            by_need[r['need']].append(r)
    strong = [r for r in rows if r['theorem'] and r['relation'] in ('full statement', 'special case') and r['relation_judged_by'] != 'one model of two']
    if strict['full statement'] + strict['special case'] == 0:
        short = (f"The proof holds no theorem that states a fact of this list in full or as a special case, when both judging models have to "
                 f"agree. For {strict['lemma only']} of the {n} facts it holds general lemmas that a proof of the fact could use, and for "
                 f"{strict['no match found']} no match was found.")
        if loose['special case'] + loose['full statement']:
            short += (" Candidates that only one of the two models accepted are left off this page, because a single model is wrong "
                      "too often; they are in the pack, marked.")
    else:
        short = (f"Of the {n} facts on this list, the proof holds a full statement for {strict['full statement']} and a special case for "
                 f"{strict['special case']}. For {strict['lemma only']} it holds only general lemmas, and for {strict['no match found']} no match was found.")
    rt = o.get('on_the_route_of_the_proof') or {'results': [], 'named_by_one_model_of_two': 0}
    res = [r for r in rt['results'] if r['use'] == 'result']; th = [r for r in rt['results'] if r['use'] == 'theory']
    if res or th:
        short += (f" On its route, the proof relies on {len(res)} published results that the field uses itself and {len(th)} about objects "
                  'the field works with, by the judgement of two models; see "On the route of the proof".')
    else:
        short += ' Of the published results the proof relies on, both models name none that the field uses.'
    out = [f"# What the proof holds for {o['name'][0].lower() + o['name'][1:]}", '',
           '**In short:** ' + short + ' The page does not say whether a theorem is new: most full statements are textbook facts, '
           'and what they gain here is a machine-checked formal version.', '',
           '| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |', '|---|---|---|']
    out += [f"| {A[k]} | {strict[k]} | {loose[k]} |" for k in RANK]
    out += ['', 'Quote the first column. The second shows how much more the screening touched.', '', '| Area | Facts | Full statement | Special case | Lemma only | No match found |', '|---|---|---|---|---|---|']
    areas = collections.OrderedDict()
    for x in o['needs']:
        areas.setdefault(x['area'], collections.Counter())[x['answer']] += 1
    out += [f"| {a.capitalize()} | {sum(c.values())} | {c['full statement']} | {c['special case']} | {c['lemma only']} | {c['no match found']} |" for a, c in areas.items()]
    all_reviews = [r for rs_list in reviews.values() for r in rs_list]
    reviewers = sorted({r['reviewer'] for r in all_reviews})
    if all_reviews:
        who_clause = (
            f'One person of the field ({reviewers[0]}) has'
            if len(reviewers) == 1
            else f'{len(reviewers)} people of the field ({", ".join(reviewers)}) have'
        )
        note_word = 'note' if len(all_reviews) == 1 else 'notes'
        review_sentence = f'. {who_clause} read this page and left {len(all_reviews)} {note_word}, printed under the items they concern'
    else:
        review_sentence = ''
    out += ['',
            '## Using this page', '',
            f'- **With an AI assistant:** give it `packs/README.md`, `packs/{field}.needs.json` and `packs/{field}.jsonl`, and ask your question. '
            'The pack holds every theorem listed here with what is needed to judge it.',
            '- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. '
            'Read it before relying on a description: descriptions were written by a model.',
            '- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; '
            'the steps are in `packs/README.md`.',
            '- **The list of facts** was drafted and reviewed by language models' + review_sentence + '. Each fact is one sentence '
            'written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, '
            'the page says so under the fact. A fact that is not on the list was not looked for.', '',
            '## Correct or extend this page', '',
            'If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact '
            '(the bold letter and number in front of it, such as **' + o['needs'][0]['need'] + '**), what is wrong or missing, and what it should say. '
            'A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.', '',
            f'- **With a Hugging Face account:** [open a discussion]({HF_NEW}) and write the note there.',
            f'- **With a GitHub account:** [open an issue]({GH}?template=field_note.md&title=Note+on+{field}%3A+); the form asks for the same three things.', '',
            'A maintainer adds the note to the record with your name, or without a name if you prefer, and the page then prints it under the fact.', '',
            '## The main results of the proof and this field', '']
    out += [f"- `{m['name']}`: {m['says']}" for m in o['main_results_of_the_artifact']]
    rh = [x for x in o['needs'] if x['assumes_riemann_hypothesis']]
    out.append('')
    if rh:
        out += ['The literature of the field states these facts under the Riemann hypothesis or its generalisation. That hypothesis is among '
                'the main results above; the consequence itself is in the proof only where the answer says so:', '']
        out += [f"- **{x['need']}:** {x['text']} Answer: {A[x['answer']]}." for x in rh]
    else:
        out.append('No fact on this list is stated in the literature under the Riemann hypothesis. The list was not drafted to find such facts.')
    out += ['', '## On the route of the proof', '',
            'The facts above were looked up among the theorems that can be stated with the base library alone. The proof does its own '
            'mathematics elsewhere: it relies on 460 published results and states each as a named proposition. Stating is not proving: for 190 '
            'of them the proof holds a theorem with exactly that statement, for 207 a theorem that derives the result from hypotheses, and 63 '
            'are only stated; each entry below says which. Two models were asked which of these results the field uses, and the same for the theorems of '
            'the main line (levels 0 to 6) and for the 100 most needed definitions of the proof. The titles and descriptions '
            'were written by a model, and whether a formal statement matches the published result is for a reader of the literature to judge.', '']
    def item(r):
        who = f" ({r['named_after']})" if r['named_after'] else ''
        how = r['how'].split(' | ')[0].split(': ', 1)[-1]
        kind = '' if r.get('kind', '').startswith('published') else f" [{r.get('kind', '')}]"
        notes = reviews.get(('route', r['title']), [])
        extra = ''.join(f" Note from a reviewer of the field ({note['reviewer']}, {note['date']}): {note['finding']}" for note in notes)
        return f"- **{r.get('status', '').capitalize()}:** [{r['title']}]({r['link']}){who}{kind}. {how}{extra} In the proof: {r['in_the_proof']}; its statement needs {r['concepts_of_the_proof_in_its_statement']} definitions of the proof."
    if res:
        out += ['What the field uses itself, named by both models:', ''] + [item(r) for r in res] + ['']
    if th:
        out += ['About objects the field works with, named by both models:', ''] + [item(r) for r in th[:12]]
        if len(th) > 12:
            out.append(f'- and {len(th) - 12} more in `packs/{field}.route.jsonl`.')
        out.append('')
    if not res and not th:
        out += ['Both models named none for this field.', '']
    if rt['named_by_one_model_of_two']:
        out += [f"One of the two models named {rt['named_by_one_model_of_two']} more; they are in `packs/{field}.route.jsonl`.", '']
    out += ['## Facts with a full statement or a special case', '']
    if strong:
        out += ['| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |', '|---|---|---|---|---|---|']
        for r in sorted(strong, key=lambda r: (RANK[r['relation']], r['need'], r['theorem'])):
            alone = {True: 'yes', False: 'no'}.get(r['proof_needs_only_base_library'], 'not checked')
            out.append(f"| {r['need']} | [`{r['theorem']}`]({r['link']}) | {r['relation']} | {r['relation_judged_by']} | {library(r)} | {alone} |")
    else:
        out.append('None.')
    out += ['', '## Every fact on the list', '']
    area = None
    for x in o['needs']:
        if x['area'] != area:
            area = x['area']; out += [f'### {area.capitalize()}', '']
        out += [f"**{x['need']}:** {x['text']}", '', f"Answer: {A[x['answer']]}.", '']
        for rv in reviews.get(('need', x['need']), []):
            out += [f"Note from a reviewer of the field ({rv['reviewer']}, {rv['date']}): {rv['finding']}", '']
        ck = checks.get(x['need'])
        if ck and ck['flagged_by'] == 'both models':
            m = 'claude-opus-5.5: '
            out += [f"Note on the sentence above: two stronger models that checked it find it {ck[m + 'verdict']} as written. {ck[m + 'problem']}"
                    + (f" A precise statement, proposed by a model: {ck[m + 'precise_statement']}" if ck[m + 'precise_statement'] else '')
                    + ('' if reviews.get(('need', x['need'])) else ' Not yet confirmed by a person of the field.'), '']
        rs = sorted((r for r in by_need.get(x['need'], []) if r['relation_judged_by'] != 'one model of two' and r['relation'] in RANK), key=lambda r: (RANK[r['relation']], r['theorem']))
        shown = [r for r in rs if r['relation'] != 'lemma only']
        for r in shown:
            notes = [A[r['relation']], 'judged by ' + r['relation_judged_by'] if r['relation_judged_by'].endswith('models') else r['relation_judged_by'], library(r)]
            out.append(f"- [`{r['theorem']}`]({r['link']}) ({'; '.join(notes)}): {r['description']}")
        lemmas = [r for r in rs if r['relation'] == 'lemma only']
        if lemmas:
            names = ', '.join(f"[`{r['theorem']}`]({r['link']})" for r in lemmas[:4])
            out.append(f"- Lemmas that a proof could use ({len(lemmas)}): {names}" + (f" and {len(lemmas) - 4} more" if len(lemmas) > 4 else '') + '. Descriptions are in the pack.')
        if rs:
            out.append('')
    open(os.path.join(BASE, 'fields', field + '.md'), 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n')
    return o['name'], n, strict, loose, len(res), len(th)


def main():
    fields = sorted(os.path.basename(p)[:-len('.needs.json')] for p in glob.glob(os.path.join(PACKS, '*.needs.json')))
    info = {f: page(f) for f in fields}
    total, total_loose = collections.Counter(), collections.Counter()
    for _, _, s, l, _, _ in info.values():
        total.update(s); total_loose.update(l)
    needs = sum(v[1] for v in info.values())
    out = ['# What the proof holds, field by field', '',
           'Find your field, open its page, and read the first paragraph: it says whether the proof holds a machine-checked statement of the '
           'facts your field relies on. Or give your AI assistant the pack of your field (`packs/README.md` says how) and ask it.', '',
           'Each page lists mathematical facts that the field relies on and, for each, the answer of the catalogue: a full statement, '
           'a special case, only a lemma that a proof could use, or no match found. Two small models judged every candidate, and the weaker '
           'answer counts. Every full statement and special case was then judged by stronger models of different vendors against the Lean statement and the '
           'conditions that its file declares before it. The last column counts a fact as '
           'soon as one model saw a full statement or a special case. "On the route" counts the published results that the proof relies on and that '
           'both models say the field uses itself (results) or works with the objects of (theory); see the section of that name on each page.', '',
           '| Field | Facts | Full statement | Special case | Lemma only | No match found | Full statement or special case, one model enough | On the route: results, theory | Pack |',
           '|---|---|---|---|---|---|---|---|---|']
    for f in sorted(fields, key=lambda f: (-info[f][2]['full statement'], -info[f][2]['special case'], f)):
        name, n, s, l, nres, nth = info[f]
        out.append(f"| [{name}]({f}.md) | {n} | {s['full statement']} | {s['special case']} | {s['lemma only']} | {s['no match found']} | "
                   f"{l['full statement'] + l['special case']} | {nres}, {nth} | [`{f}`](packs/{f}.jsonl) |")
    out += ['', f"Over the {needs} facts: full statement {total['full statement']}, special case {total['special case']}, lemma only "
            f"{total['lemma only']}, no match found {total['no match found']}. With one model being enough, {total_loose['full statement'] + total_loose['special case']} "
            'facts have a full statement or a special case.', '',
            'How to read these pages:', '',
            '- The pages do not say what is new. A full statement is often a textbook fact; here it has a machine-checked formal version, and '
            'the page says whether the checks found it in the base library (Mathlib).',
            '- "No match found" is an answer too: the screening of the cards found no theorem for that fact.',
            '- The lists of facts were drafted and reviewed by models, and signed notes of readers are printed under the item they concern. The list of a field is '
            'next to its page (`<field>_profile.json`). Every page says under "Correct or extend this page" how to send a note; it takes the identifier of the '
            'fact, what is wrong, and what it should say.',
            '- Lemma-only results are loosely related more often than the other kinds. Start with full statements and special cases.']
    open(os.path.join(BASE, 'fields', 'README.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(len(fields), 'pages;', dict(total), '| one model enough:', dict(total_loose))


if __name__ == '__main__':
    main()
