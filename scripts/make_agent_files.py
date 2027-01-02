"""Build the entry files for AI agents from results that already exist. No model is used.

An agent that is asked about this repository, or about the paper, should be able to get a number or
find a theorem without reading everything and without downloading the data. This script writes:

    llms.txt, AGENTS.md                                           where things are and how to query them
    results/facts.json                                            every headline number, with its definition and source
    results/riemann-hypothesis-alpoge-0ca81d6/schema.json         one sentence per field of a card
    results/riemann-hypothesis-alpoge-0ca81d6/cards.parquet       the cards as Parquet (for the Hugging Face search
                                                                  and filter endpoints, and for SQL)
    results/riemann-hypothesis-first-release/concepts_top1000.md  the 1,000 most needed concepts, one line each

Usage:
    python scripts/make_agent_files.py            (from the repository root; needs pyarrow for the Parquet file)

Every fact names the file it was read from. A fact taken from text is only written if the sentence it
quotes is still in that file, so facts.json cannot drift from the documents.
"""
import argparse
import csv
import gzip
import json
import os
import re

import make_open_tables
import record_facts

CARDS_DIR = 'results/riemann-hypothesis-alpoge-0ca81d6'
FIRST_DIR = 'results/riemann-hypothesis-first-release'
CODE_DIR = 'results/agent-orchestrator-3028cff'

SCHEMA = [
    ('id', 'string', 'Stable identifier of the card: <artifact>:<file>:<line>.'),
    ('artifact', 'string', 'Short name of the version of the proof the card refers to.'),
    ('commit', 'string', 'Commit of the source repository the card refers to.'),
    ('name', 'string', 'Lean name of the declaration.'),
    ('kind', 'string', 'Kind of declaration, for example theorem or lemma.'),
    ('file', 'string', 'Source file of the declaration, relative to src/ in the source repository.'),
    ('line_start', 'integer', 'Line of the file where the declaration starts.'),
    ('link', 'string', 'Link to that line of the source at the commit.'),
    ('statement_carry', 'integer', 'Size of the statement set: how many declarations of the proof the statement needs. '
                                   '0 means standalone: the base library (Mathlib) is enough to state it.'),
    ('object_tags', 'list of strings', 'Base-library constants that occur in the statement, the rarest first, at most 6.'),
    ('library_area', 'list of strings', 'Areas of the base library those constants come from, two folders deep.'),
    ('suggested_home', 'string', 'Module of the base library that defines most of those constants.'),
    ('library_search', 'string', 'Link to a Loogle query for base-library declarations that mention all the object tags.'),
    ('gloss', 'string', 'Description: the statement in plain language, written by a model from the statement and the conditions that its file declares before it.'),
    ('section_hypotheses', 'list of strings', 'Names of the hypotheses that the theorem takes from an `include` of its section. The lines '
                                              'of the statement do not show them; the description states them.'),
    ('gloss_model', 'string', 'Model that wrote the description.'),
    ('overlap', 'string', 'Result of the overlap check: whether library search or one step of '
                          'automation proves the statement from the base library alone.'),
    ('closed_by', 'string', 'Which check proved the statement, where one did.'),
    ('library_lemmas', 'list of strings', 'Base-library theorems the library search named, where it proved the statement.'),
    ('checks_run', 'list of strings', 'The checks that were run on the statement.'),
    ('check_note', 'string', 'Note on a check that did not finish.'),
    ('proof_standalone', 'boolean', 'Result of putting the proof back: true when the theorem with its own proof compiles '
                                    'against the base library alone, given the namespaces and the open and variable commands '
                                    'of its file; false when the proof needs something of the proof artifact. Absent when the '
                                    'proof could not be cut out. scripts/gleaner_take.py writes such a theorem out as a Lean file.'),
    ('proof_axioms', 'list of strings', 'For a card with proof_standalone true: the axioms that Lean reports for the theorem '
                                        'with its proof (`#print axioms`). An empty list means no axiom. propext, '
                                        'Classical.choice and Quot.sound are the standard axioms of Lean. Absent when not run.'),
    ('gloss_check', 'object', 'Check of the description by a model of another vendor that saw the statement: faithful, '
                              'self_contained, problem and model.'),
    ('library_match', 'object', 'Present where a deeper lookup found the fact in the base library: declaration (the base-library '
                                'declaration), relation (same, library_is_more_general or library_is_a_special_case) and certified_by. '
                                'The lookup was run on the cards that answer a field need in full or as a special case; a short proof of '
                                'the statement from the base library compiles. Two lookups with two models; tags/library_lookup.csv has one row per card looked up.'),
    ('use', 'list of objects', 'Needs of applied fields that the statement answers. Each entry has field, need (the '
                               'identifier in the field profile), sources (the answer of each judging model: direct, '
                               'special_case, tool or background), level (1 when both models gave an answer, 2 when '
                               'one did) and reason.'),
]
PARQUET_EXTRA = [
    ('use_fields', 'list of strings', 'Parquet only: the fields named in use.'),
    ('use_needs', 'list of strings', 'Parquet only: field:need for each entry of use, for example cryptography:L3.'),
    ('use_best_level', 'integer', 'Parquet only: the smallest level among the entries of use.'),
    ('use_json', 'string', 'Parquet only: the use list as JSON text.'),
    ('gloss_check_json', 'string', 'Parquet only: the gloss_check object as JSON text.'),
    ('library_match_json', 'string', 'Parquet only: the library_match object as JSON text.'),
]


def read_cards(root):
    with gzip.open(os.path.join(root, CARDS_DIR, 'cards.jsonl.gz'), 'rt') as fh:
        return [json.loads(line) for line in fh if line.strip()]


def field_table(root):
    """Rows of the table in fields/README.md: field, needs, direct, special case, tool, none, statements tagged."""
    rows = []
    for line in open(os.path.join(root, CARDS_DIR, 'fields', 'README.md'), encoding='utf-8'):
        m = re.match(r'\| \[(.+?)\]\((.+?)\.md\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
        if m:
            rows.append({'name': m.group(1), 'field': m.group(2), 'needs': int(m.group(3)), 'direct': int(m.group(4)),
                         'special_case': int(m.group(5)), 'tool': int(m.group(6)), 'none': int(m.group(7)),
                         'statements_tagged': int(m.group(8))})
    return rows


def build_facts(root, cards, tables):
    facts, missing = [], []

    def add(fid, value, unit, definition, source, script=None, numerator=None, denominator=None):
        assert os.path.exists(os.path.join(root, source)), source
        f = {'id': fid, 'value': value, 'unit': unit, 'definition': definition}
        if numerator is not None:
            f['numerator'], f['denominator'] = numerator, denominator
        f['source'] = source
        if script:
            f['script'] = script
        facts.append(f)

    def share(fid, num, den, definition, source, script=None):
        add(fid, round(100 * num / den, 1), 'percent', definition, source, script, num, den)

    def quoted(fid, value, unit, definition, source, sentence):
        text = open(os.path.join(root, source), encoding='utf-8').read()
        if sentence in text:
            add(fid, value, unit, definition + ' Quoted from the source: "' + sentence + '"', source)
        else:
            missing.append(fid)

    core = 'scripts/gleaner_core.py'
    src = FIRST_DIR + '/summary.json'
    s = json.load(open(os.path.join(root, src)))
    v = json.load(open(os.path.join(root, FIRST_DIR, 'version.json')))
    add('first_release.commit', v.get('commit'), 'commit', 'Commit of the first release of the proof, the version the core was run on.',
        FIRST_DIR + '/version.json')
    add('first_release.declarations', s['entries'], 'declarations', 'Declarations (definitions and theorems) in the first release.', src, core)
    add('first_release.theorems', s['theorems'], 'theorems', 'Theorems in the first release.', src, core)
    add('first_release.definitions', s['definitions'], 'definitions', 'Definitions in the first release.', src, core)
    add('first_release.dependencies', s['edges'], 'dependencies', 'Dependencies between declarations of the first release.', src, core)
    add('core.seconds', s['seconds'], 'seconds', 'Running time of the core (list, statement sets and proof sets, groups, concepts) on '
        'the first release, on the machine that produced these files. No model is used.', src, core)
    t = s['theorems']
    alone, base = s['theorems_standalone'], s['theorems_needing_only_base_definitions']
    share('standalone_theorem_share', alone, t, 'Theorems of the first release whose statement set is empty (standalone: the '
          'base library is enough to state them), out of all its theorems.', src, core)
    add('theorems_needing_only_base_concepts', base, 'theorems', 'Theorems that are not standalone and whose statement needs only '
        'definitions built directly from the base library.', src, core)
    share('standalone_or_base_concepts_share', alone + base, t, 'Theorems that are standalone or need only definitions built '
          'directly from the base library, out of all theorems.', src, core)
    for key, fid, what in (('<=1', 'statement_set_at_most_1_share', 'at most 1 declaration'),
                           ('<=10', 'statement_set_at_most_10_share', 'at most 10 declarations')):
        add(fid, round(100 * s['theorem_statement_carry'][key], 1), 'percent', f'Theorems whose statement set has {what} of the proof.', src, core)
    add('standalone_proof_set_empty_share', round(100 * s['standalone_theorem_proof_carry']['<=0'], 1), 'percent',
        'Standalone theorems whose proof set is empty: statement and proof need only the base library.', src, core)
    add('standalone_proof_set_at_most_10_share', round(100 * s['standalone_theorem_proof_carry']['<=10'], 1), 'percent',
        'Standalone theorems whose proof set has at most 10 declarations of the proof.', src, core)
    for key, fid, what in (('<=0', 'proof_cites_no_theorem_share', 'no theorem'), ('<=3', 'proof_cites_at_most_3_share', 'at most 3 theorems'),
                           ('<=10', 'proof_cites_at_most_10_share', 'at most 10 theorems')):
        add(fid, round(100 * s['theorem_proof_uses'][key], 1), 'percent', f'Theorems whose proof cites {what} of the proof directly.', src, core)
    add('concepts', s['concepts'], 'concepts', 'Concepts the proof introduces: its own definitions that the statement of another '
        'declaration needs.', src, core)
    add('concepts_built_from_base_library', s['concepts_built_from_base_library'], 'concepts', 'Concepts defined directly from the base library.', src, core)
    add('concepts_needed_by_100_or_more', s['concepts_with_100_or_more_dependents'], 'concepts', 'Concepts that 100 or more declarations need.', src, core)
    add('groups', s['groups'], 'groups', 'Groups: sets of declarations with the same non-empty statement set of at most 30 members.', src, core)
    grouped = s['entries_in_groups']
    add('grouped_declarations', grouped, 'declarations', 'Declarations that belong to a group.', src, core)
    add('groups_with_5_or_more', s['groups_with_5_or_more'], 'groups', 'Groups with at least 5 members.', src, core)
    for k, n in s['entries_covered_by_most_needed_concepts'].items():
        share(f'top_{k}_concepts_coverage_share', n, grouped, f'Grouped declarations whose statement set lies within the {int(k):,} '
              'most needed concepts, out of all grouped declarations.', src, core)
    ready = sum(n for k, n in s['standalone_theorem_splits'].items() if k.startswith('empty |'))
    add('standalone_theorems_with_base_only_proof', ready, 'theorems', 'Standalone theorems of the first release whose proof set is '
        'empty: statement and reference proof need only the base library (the problem set).', src, core)

    csrc = CARDS_DIR + '/cards.jsonl.gz'
    add('cards', len(cards), 'cards', 'Cards: standalone theorem statements of the consolidated version, one record each.', csrc, 'scripts/make_cards.py')
    add('cards_with_use_tag', sum(1 for c in cards if c.get('use')), 'cards', 'Cards with at least one use tag of an applied field.', csrc, 'scripts/field_bridge.py')
    checked = [c for c in cards if c.get('overlap')]
    add('overlap_checked_cards', len(checked), 'cards', 'Cards on which the overlap check was run.', csrc, 'scripts/overlap_check.py')
    if checked:
        share('overlap.library_search_share', sum(1 for c in checked if c.get('closed_by') == 'exact?'), len(checked),
              'Checked cards that library search (`exact?`) proved from the base library: the overlap field says `in library`.', csrc, 'scripts/overlap_check.py')
        share('overlap.one_step_share', sum(1 for c in checked if c.get('closed_by') not in (None, '', 'exact?')), len(checked),
              'Checked cards that library search did not prove and one step of general automation did: the overlap field says `trivial`.', csrc, 'scripts/overlap_check.py')
        share('overlap.proved_by_base_library_share', sum(1 for c in checked if c.get('closed_by')), len(checked),
              'Checked cards that library search or one step of automation proved from the base library. A lower bound on the overlap '
              'with the base library: the same fact stated in another form is not found by one step.', csrc, 'scripts/overlap_check.py')
    put_back = [c for c in cards if c.get('proof_standalone') is not None]
    add('proof_put_back_cards', len(put_back), 'cards', 'Cards whose own proof was put back and compiled without the definitions of the proof.',
        csrc, 'scripts/proof_check.py')
    if put_back:
        share('proof_standalone_share', sum(1 for c in put_back if c['proof_standalone']), len(put_back),
              'Of these cards, those whose theorem compiles with its own proof against the base library alone.', csrc, 'scripts/proof_check.py')
    with_axioms = [c for c in cards if c.get('proof_axioms') is not None]
    add('proof_axioms_cards', len(with_axioms), 'cards', 'Cards with proof_standalone true for which Lean reported the axioms of the theorem with its proof.',
        csrc, 'scripts/proof_check.py')
    add('proof_standard_axioms_only_cards', sum(1 for c in with_axioms if c['proof_axioms']
                                                and set(c['proof_axioms']) <= {'propext', 'Classical.choice', 'Quot.sound'}), 'cards',
        'Of these, cards whose theorem with its proof uses one or more of the standard axioms of Lean (propext, Classical.choice, '
        'Quot.sound) and no other axiom. The cards that use no axiom are counted apart.', csrc, 'scripts/proof_check.py')
    add('proof_no_axiom_cards', sum(1 for c in with_axioms if not c['proof_axioms']), 'cards',
        'Of these, cards whose theorem with its proof uses no axiom.', csrc, 'scripts/proof_check.py')
    rpath = os.path.join(root, CARDS_DIR, 'reuse_checks.json')
    if os.path.exists(rpath):
        rc, rsrc = json.load(open(rpath)), CARDS_DIR + '/reuse_checks.json'
        share('compile_alone_sample_share', rc['compile_alone']['compile'], rc['compile_alone']['sample'],
              'Sampled cards with proof_standalone true whose theorem compiles with its own proof when only the statements of its own file are present.',
              rsrc, 'scripts/proof_check.py')
        share('take_out_theorem_share', rc['take_out']['of_these_compile'], rc['take_out']['theorems_taken_one_by_one'],
              'Sampled cards with proof_standalone true that scripts/gleaner_take.py writes out as a file that imports the base library alone and compiles.',
              rsrc, 'scripts/gleaner_take.py')
        share('take_out_file_share', rc['take_out']['files_that_compile'], rc['take_out']['files_taken_whole'],
              'Sampled source files whose theorems with proof_standalone true scripts/gleaner_take.py writes out together as one file that compiles.',
              rsrc, 'scripts/gleaner_take.py')
        if 'take_out_third_sample' in rc:
            t3 = rc['take_out_third_sample']
            share('take_out_third_sample_theorem_share', t3['of_these_compile'], t3['theorems_taken_one_by_one'],
                  'The same on a third sample, after the file that the script writes was changed to set the option maxSynthPendingDepth to 3.',
                  rsrc, 'scripts/gleaner_take.py')
            share('take_out_third_sample_file_share', t3['files_that_compile'], t3['files_taken_whole'],
                  'Sampled source files of the third sample whose theorems with proof_standalone true the script writes out together as one file that compiles.',
                  rsrc, 'scripts/gleaner_take.py')
    gpath = os.path.join(root, CARDS_DIR, 'tags', 'library_gaps.csv')
    if os.path.exists(gpath):
        with open(gpath, newline='') as fh:
            used = [int(r['used_by']) for r in csv.DictReader(fh)]
        gsrc = CARDS_DIR + '/tags/library_gaps.csv'
        add('not_found_in_base_library_listed', len(used), 'theorems', 'Cards that the overlap check did not find in the base library and no deeper lookup certified, '
            'matched to a theorem of the first release, cards with the same statement counted once. A list of candidates, not of certain gaps.', gsrc, 'scripts/make_library_gaps.py')
        add('not_found_in_base_library_used_by_10_or_more', sum(u >= 10 for u in used), 'theorems',
            'Of these, theorems that 10 or more declarations of the first release use.', gsrc, 'scripts/make_library_gaps.py')
        add('not_found_in_base_library_used_by_100_or_more', sum(u >= 100 for u in used), 'theorems',
            'Of these, theorems that 100 or more declarations of the first release use.', gsrc, 'scripts/make_library_gaps.py')
    gchecked = [c for c in cards if c.get('gloss_check')]
    add('cards_with_description_check', len(gchecked), 'cards', 'Cards whose description was checked by a model of another vendor.', csrc, 'scripts/describe_with_conditions.py')
    if gchecked:
        share('cards.description_faithful_and_self_contained_share',
              sum(1 for c in gchecked if c['gloss_check'].get('faithful') and c['gloss_check'].get('self_contained')), len(gchecked),
              'Checked card descriptions that the checking model found both faithful to the statement and readable without the proof.',
              csrc, 'scripts/describe_with_conditions.py')
        share('cards.description_faithful_share', sum(1 for c in gchecked if c['gloss_check'].get('faithful')), len(gchecked),
              'Checked card descriptions that the checking model found faithful to the statement.', csrc, 'scripts/describe_with_conditions.py')
    add('cards_with_library_match', sum(1 for c in cards if c.get('library_match')), 'cards', 'Cards for which a deeper lookup found a base-library '
        'declaration from which a short proof of the statement compiles (run on the cards that answer a field need in full or as a special case).',
        csrc, 'scripts/lookup_library.py')
    frun = os.path.join(root, CARDS_DIR, 'full_run.json')
    if os.path.exists(frun):
        fr, fsrc0 = json.load(open(frun)), CARDS_DIR + '/full_run.json'
        cc0 = fr['concept_cards']
        add('concept_cards', cc0['concepts'], 'concepts', 'Most needed concepts that have a concept card with a description.',
            FIRST_DIR + '/concept_cards.jsonl.gz', 'scripts/describe.py')
        if cc0.get('checked'):
            share('concept_cards.description_faithful_and_self_contained_share', cc0['both'], cc0['checked'],
                  'Concept descriptions that the checking model found both faithful and readable without the proof.', fsrc0, 'scripts/describe.py')
            share('concept_cards.description_faithful_share', cc0['faithful'], cc0['checked'],
                  'Concept descriptions that the checking model found faithful to the definition.', fsrc0, 'scripts/describe.py')
            for kind, fid in (('built on the base library alone', 'base'), ('needs other concepts of the proof', 'own')):
                k0 = fr['concept_cards_by_class'].get(kind, {})
                if k0.get('checked'):
                    share(f'concept_cards.{fid}.description_faithful_and_self_contained_share', k0['both'], k0['checked'],
                          f'The same share among concepts whose definition {kind.replace("built", "is built")}.', fsrc0, 'scripts/describe.py')
    vv = json.load(open(os.path.join(root, CARDS_DIR, 'version.json')))
    add('consolidated.commit', vv['commit'], 'commit', 'Commit of the consolidated version of the proof, the version the cards refer to.', CARDS_DIR + '/version.json')

    rows = field_table(root)
    fsrc = CARDS_DIR + '/fields/README.md'
    needs = sum(r['needs'] for r in rows)
    add('fields', len(rows), 'fields', 'Applied fields with a field profile and a page of results.', fsrc, 'scripts/field_bridge.py')
    add('field_needs', needs, 'needs', 'Needs (mathematical facts a field relies on) over all field profiles.', fsrc, 'scripts/field_profile.py')
    matched = sum(r['direct'] + r['special_case'] + r['tool'] for r in rows)
    level = sum(r['direct'] + r['special_case'] for r in rows)
    share('field_needs_matched_share', matched, needs, 'Needs for which both judging models accept a theorem of the catalogue as '
          'the full statement, a special case, or a lemma used to prove or apply the fact.', fsrc, 'scripts/field_bridge.py')
    share('field_needs_statement_level_share', level, needs, 'Needs for which both judging models accept a theorem as the full '
          'statement of the fact or a special case of it.', fsrc, 'scripts/field_bridge.py')
    for r in rows:
        add(f'field.{r["field"]}.needs', r['needs'], 'needs', f'Needs in the field profile "{r["name"]}".', fsrc)
        add(f'field.{r["field"]}.statement_level', r['direct'] + r['special_case'], 'needs',
            f'Needs of "{r["name"]}" answered by a full statement or a special case (both judging models agree).', fsrc)

    c = json.load(open(os.path.join(root, CODE_DIR, 'summary.json')))
    cs = CODE_DIR + '/summary.json'
    add('code_case.declarations', c['entries'], 'declarations', 'Declarations in the code-base case (agent-orchestrator, TypeScript).', cs, core)
    add('code_case.dependencies', c['edges'], 'dependencies', 'Dependencies between declarations in the code-base case.', cs, core)
    share('code_case.standalone_function_share', c['theorems_standalone'], c['theorems'], 'Functions of the code-base case whose signature '
          'needs only the language and third-party types, out of all its functions.', cs, core)
    add('code_case.concepts', c['concepts'], 'concepts', 'Concepts (own types that a signature needs) in the code-base case.', cs, core)

    ml, cc, tg = tables['main_line'], tables['concepts'], tables['tags']
    msrc = FIRST_DIR + '/main_line.json'
    add('main_line.levels', ml['levels'], 'levels', 'Levels of the main line: starting from the main theorem, level 1 holds the '
        'theorems its proof cites directly, level 2 the theorems those proofs cite, and so on.', msrc, 'scripts/make_open_tables.py')
    share('main_line.theorem_share', ml['theorems_on_the_main_line'], ml['theorems'], 'Theorems of the first release that the main '
          'theorem reaches through direct citations in proofs, out of all its theorems.', msrc, 'scripts/make_open_tables.py')
    add('main_line.theorems_on_levels_1_to_5', sum(ml['theorems_per_level'][1:6]), 'theorems', 'Theorems on levels 1 to 5 of the main '
        'line; main_line.md lists them by name.', msrc, 'scripts/make_open_tables.py')
    ksrc, n_concepts = FIRST_DIR + '/concepts.csv.gz', sum(cc['all'].values())
    for key, what in (('abbreviation', 'abbreviations built directly from the base library, that is, a new name for something the base library can already express'),
                      ('base', 'other definitions built directly from the base library'),
                      ('own', 'definitions that need other concepts of the proof')):
        share(f'concepts.{key}_share', cc['all'].get(key, 0), n_concepts, f'Concepts that are {what}, out of all concepts.', ksrc, 'scripts/make_open_tables.py')
        add(f'concepts.{key}_among_top_100', cc['top_100'].get(key, 0), 'concepts', f'Among the 100 most needed concepts, those that are {what}.', ksrc, 'scripts/make_open_tables.py')
    tsrc = CARDS_DIR + '/tags/field_needs.csv'
    for key, what in (('direct', 'a theorem that both judging models accept as the full statement of the fact'),
                      ('special_case', 'a theorem that both judging models accept as a special case of the fact, and none as the full statement'),
                      ('tool', 'a lemma used to prove or apply the fact, and no statement of it'), ('none', 'no match that both judging models accept')):
        share(f'field_needs.best_answer_{key}_share', tg['needs_by_best_answer'].get(key, 0), needs, f'Needs whose best answer is {what}. '
              'Cards that take a hypothesis of the proof from a section do not count, and answers read against the Lean statement '
              '(reviewed_answers.csv) replace those of the models.', tsrc, 'scripts/make_open_tables.py')
        share(f'field_needs.best_answer_of_the_models_{key}_share', tg['needs_by_best_answer_of_the_models'].get(key, 0), needs,
              f'Needs whose best answer, going by the two judging models alone, is {what}.', tsrc, 'scripts/make_open_tables.py')
    asum = os.path.join(root, CARDS_DIR, 'audit', 'section_hypotheses_summary.json')
    if os.path.exists(asum):
        au, asrc, ascr = json.load(open(asum)), CARDS_DIR + '/audit/section_hypotheses_summary.json', 'scripts/audit_section_hypotheses.py'
        add('audit.statements_checked', au['cards'], 'statements', 'Statements that the compile check found standalone and that the audit of '
            'section hypotheses examined.', asrc, ascr)
        share('audit.with_included_section_hypothesis_share', au['cards_with_included_hypothesis'], au['cards'], 'Of these statements, those '
              'whose theorem takes a hypothesis from an `include` of its section, so the lines of the statement do not show the whole statement.', asrc, ascr)
        share('audit.not_standalone_share', au['cards_with_hypothesis_tied_to_the_proof'], au['cards'], 'Of these statements, those whose included '
              'section hypothesis is stated with a definition of the proof: these theorems are not standalone and have no card.', asrc, ascr)
        add('cards.with_section_hypotheses', sum(1 for c in cards if c.get('section_hypotheses')), 'cards', 'Cards whose theorem takes a hypothesis '
            'from its section; their description was written from the statement together with these hypotheses.', CARDS_DIR + '/cards.jsonl.gz',
            'scripts/apply_section_audit.py')
    psum = os.path.join(root, FIRST_DIR, 'published', 'summary.json')
    if os.path.exists(psum):
        ps, psrc, pscr = json.load(open(psum)), FIRST_DIR + '/published/summary.json', 'scripts/published_statements.py'
        add('published.named_propositions', ps['named_propositions'], 'propositions', 'Named propositions in the namespace '
            'GlobalTheory.Published of the first release: definitions of type Prop, each giving a name to a statement, usually a published result.', psrc, pscr)
        share('published.stated_exactly_by_a_theorem_share', ps['stated_as']['exact'], ps['named_propositions'], 'Named propositions for which '
              'a theorem of the proof has exactly this proposition as its statement.', psrc, pscr)
        share('published.conclusion_of_a_theorem_share', ps['stated_as']['conclusion'], ps['named_propositions'], 'Named propositions that no '
              'theorem states exactly and that a theorem has as its conclusion after hypotheses.', psrc, pscr)
        share('published.used_by_a_main_result_share', ps['used_by_a_main_result'], ps['named_propositions'], 'Named propositions that one of '
              'the five main results depends on.', psrc, pscr)
        add('published.statement_set_median', ps['statement_carry']['median'], 'declarations', 'Median size of the statement set of a named proposition.', psrc, pscr)
        add('published.folder_declarations', ps['folder_declarations'], 'declarations', 'Declarations in the folder PublishedTheorems of the first release.', psrc, pscr)
        add('published.folder_theorems', ps['folder_theorems'], 'theorems', 'Theorems in the folder PublishedTheorems.', psrc, pscr)
    add('object_tags.distinct', tg['object_tags'], 'tags', 'Distinct object tags on the cards.', CARDS_DIR + '/tags/object_tags.csv', 'scripts/make_open_tables.py')
    add('library_areas.distinct', tg['library_area'], 'areas', 'Distinct areas of the base library on the cards.', CARDS_DIR + '/tags/library_areas.csv', 'scripts/make_open_tables.py')

    add('consolidated.statements_checked', json.load(open(os.path.join(root, 'results/runs/compile_check_statements.json')))['statements_checked'],
        'statements', 'Theorem statements of the consolidated version that the compile check examined.',
        'results/runs/compile_check_statements.json', 'scripts/compile_check_statements.py')
    se = json.load(open(os.path.join(root, 'results/runs/search_eval.json')))
    add('search.target_first_share', se['default_recipe']['first'], 'percent', 'Plain-language queries for which the default search recipe '
        'ranks the target first.', 'results/runs/search_eval.json', 'scripts/search_cards.py')
    add('search.target_top_ten_share', se['default_recipe']['top_ten'], 'percent', 'Plain-language queries for which the target is within '
        'the first ten results.', 'results/runs/search_eval.json', 'scripts/search_cards.py')
    add('search.query_as_written_first_share', se['query_as_written']['first'], 'percent', 'The same with the query used as written: target first.',
        'results/runs/search_eval.json', 'scripts/search_cards.py')
    add('search.query_as_written_top_ten_share', se['query_as_written']['top_ten'], 'percent', 'The same with the query used as written: '
        'target within the first ten.', 'results/runs/search_eval.json', 'scripts/search_cards.py')
    sm_path = 'results/runs/sample_measurements.json'
    sm = json.load(open(os.path.join(root, sm_path)))
    add('word_search.query_seconds', sm['word_search']['query_seconds'], 'seconds', 'Time of one query of the word search, which needs no model and no GPU.',
        sm_path, 'scripts/search_cards.py')
    add('word_search.index_seconds', sm['word_search']['index_seconds'], 'seconds', 'Time to build the word-search index over the cards.',
        sm_path, 'scripts/search_cards.py')
    add('descriptions.cost_usd', sm['descriptions']['cost_usd'], 'US dollars', 'Cost of writing the descriptions of the cards, at list price.',
        sm_path, 'scripts/describe_with_conditions.py')
    o = sm['overlap_sample']
    share('overlap.library_search_sample_share', o['closed_by_library_search'], o['statements'], 'Share of a random sample of 500 standalone '
          'statements that library search proved from the base library.', sm_path, 'scripts/overlap_check.py')
    share('overlap.one_step_sample_share', o['closed_by_one_step_of_automation'], o['statements'], 'Share of the same sample that one step of '
          'automation proved, among those that library search did not.', sm_path, 'scripts/overlap_check.py')
    # answers of the stronger models and of the reviews
    lpath = os.path.join(root, CARDS_DIR, 'tags', 'library_lookup.csv')
    if os.path.exists(lpath):
        lsrc, lscr = CARDS_DIR + '/tags/library_lookup.csv', 'scripts/lookup_library.py'
        lk = list(csv.DictReader(open(lpath, encoding='utf-8')))
        cert = [r for r in lk if r['certified_by_a_compiled_proof'] == 'True']
        add('library_lookup.cards', len(lk), 'cards', 'Cards on which the deeper lookup in the base library was run: cards that answer a '
            'need of a field in full or as a special case. Two lookups with two models; one row per card.', lsrc, lscr)
        add('library_lookup.certified', len(cert), 'cards', 'Of these, cards for which a short proof of the statement from the base library '
            'compiles, so the base library has the fact.', lsrc, lscr)
        add('library_lookup.named_exists_not_certified', sum(1 for r in lk if r not in cert and r['library_declaration']
            and r['declaration_exists_in_current_mathlib'] == 'True'), 'cards', 'Cards for which the model named a declaration that exists in '
            'current Mathlib and no proof from it compiled: a pointer for a reader, not a finding.', lsrc, lscr)
        add('library_lookup.none', sum(1 for r in lk if r not in cert and not r['library_declaration']), 'cards',
            'Cards for which the model named no declaration of the base library.', lsrc, lscr)
    cdir = os.path.join(root, CARDS_DIR, 'fields', 'checks')
    if os.path.isdir(cdir):
        both = ok = flag = bad = 0
        for fn in sorted(os.listdir(cdir)):
            if not fn.endswith('.csv'):
                continue
            for r in csv.DictReader(open(os.path.join(cdir, fn), encoding='utf-8')):
                v = [r[k] for k in r if k.endswith(': verdict') and r[k]]
                if len(v) < 2:
                    continue
                both += 1
                ok += all(x == 'correct' for x in v)
                flag += all(x != 'correct' for x in v)
                bad += all(x == 'incorrect' for x in v)
        ksrc, kscr = CARDS_DIR + '/fields/checks', 'scripts/check_needs.py'
        add('needs_check.needs_with_two_answers', both, 'needs', 'Needs whose sentence two stronger models checked without seeing each '
            'other or any human review.', ksrc, kscr)
        share('needs_check.both_correct_share', ok, both, 'Of these, needs whose sentence both models found correct as written.', ksrc, kscr)
        share('needs_check.both_flag_share', flag, both, 'Of these, needs whose sentence both models found imprecise or incorrect as written.', ksrc, kscr)
        share('needs_check.both_incorrect_share', bad, both, 'Of these, needs whose sentence both models found incorrect as written.', ksrc, kscr)
    rpath = os.path.join(root, CARDS_DIR, 'tags', 'referee_answers.jsonl')
    if os.path.exists(rpath):
        ref = [json.loads(line) for line in open(rpath, encoding='utf-8') if line.strip()]
        add('referee.pairs', len(ref), 'pairs', 'Pairs of a need and a theorem that a stronger model judged again against the Lean statement: '
            'pairs that only one of the two small models had accepted, and pairs whose need was restated.',
            CARDS_DIR + '/tags/referee_answers.jsonl', 'scripts/referee.py')
    kpath = os.path.join(root, CARDS_DIR, 'tags', 'referee_counted_answers.jsonl')
    if os.path.exists(kpath):
        given = {}
        for r in map(json.loads, open(kpath, encoding='utf-8')):
            given.setdefault((r['field'], r['need'], r['card']), {})[r['model']] = r
        ksrc, kscr = CARDS_DIR + '/tags/referee_counted_answers.jsonl', 'scripts/referee.py'
        add('referee_counted.pairs', len(given), 'pairs', 'Pairs of a need and a theorem that counted as a full statement or a special case and that '
            'stronger models of different vendors judged against the Lean statement with the conditions its file declares before it.', ksrc, kscr)
        add('referee_counted.judged_by_a_third_model', sum(len(v) == 3 for v in given.values()), 'pairs', 'Of these, pairs on which the first two '
            'models differed, so that a third model judged them.', ksrc, kscr)
    vpath = os.path.join(root, CARDS_DIR, 'fields', 'reviews.csv')
    if os.path.exists(vpath):
        rv = list(csv.DictReader(open(vpath, encoding='utf-8')))
        add('human_reviews.notes', len(rv), 'notes', 'Notes of people of a field on the page of their field.', CARDS_DIR + '/fields/reviews.csv')
        add('human_reviews.fields', len({r['field'] for r in rv}), 'fields', 'Fields whose page a person of the field has read.',
            CARDS_DIR + '/fields/reviews.csv')
    spath = os.path.join(root, FIRST_DIR, 'published', 'field_links_summary.json')
    if os.path.exists(spath):
        fl = json.load(open(spath))
        ssrc, sscr = FIRST_DIR + '/published/field_links_summary.json', 'scripts/route_fields.py'
        add('route.units_asked', sum(fl['units_asked'].values()), 'units', 'Published results that the proof relies on, theorems on the first '
            'levels of its main line and its most needed own concepts, for which two models were asked which fields use them.', ssrc, sscr)
        add('route.links_named_by_both_models', fl['links_named_by_both_models'], 'links', 'Links between such a unit and a field that both '
            'models named.', ssrc, sscr)
        add('route.fields_with_a_link', fl['fields_with_a_link_named_by_both_models'], 'fields', 'Fields with at least one such link.', ssrc, sscr)
        for key, fid in [('proved in the proof', 'proved'), ('derived from hypotheses, not proved outright', 'derived_from_hypotheses'),
                         ('stated only', 'stated_only')]:
            add('route.published_links.' + fid, fl['links_named_by_both_models_by_status'].get(key, 0), 'links',
                f'Links to a published result whose status in the proof is "{key}".', ssrc, sscr)
    record_facts.add_all(root, cards, facts, add, share, quoted)
    return facts, missing


def write_parquet(root, cards):
    import pyarrow as pa
    import pyarrow.parquet as pq
    strings = ['id', 'artifact', 'commit', 'name', 'kind', 'file', 'link', 'suggested_home', 'library_search', 'gloss',
               'gloss_model', 'overlap', 'closed_by', 'check_note']
    lists = ['object_tags', 'library_area', 'library_lemmas', 'checks_run', 'section_hypotheses', 'proof_axioms']
    cols = {k: [c.get(k) for c in cards] for k in strings}
    cols['proof_standalone'] = [c.get('proof_standalone') for c in cards]
    cols['gloss_check_json'] = [json.dumps(c['gloss_check'], ensure_ascii=False) if c.get('gloss_check') else None for c in cards]
    cols['library_match_json'] = [json.dumps(c['library_match'], ensure_ascii=False) if c.get('library_match') else None for c in cards]
    cols['line_start'] = [c.get('line_start') for c in cards]
    cols['statement_carry'] = [c.get('statement_carry') for c in cards]
    for k in lists:
        cols[k] = [[str(x) for x in c.get(k) or []] for c in cards]
    # An empty list of axioms means no axiom; a card on which the axioms were not asked for has no value.
    cols['proof_axioms'] = [None if c.get('proof_axioms') is None else [str(x) for x in c['proof_axioms']] for c in cards]
    cols['use_fields'] = [sorted({u['field'] for u in c.get('use') or []}) for c in cards]
    cols['use_needs'] = [[f"{u['field']}:{u['need']}" for u in c.get('use') or []] for c in cards]
    cols['use_best_level'] = [min((u['level'] for u in c['use']), default=None) if c.get('use') else None for c in cards]
    cols['use_json'] = [json.dumps(c['use'], ensure_ascii=False) if c.get('use') else None for c in cards]
    order = [n for n, _, _ in SCHEMA if n in cols] + [n for n, _, _ in PARQUET_EXTRA]
    table = pa.table({k: cols[k] for k in order})
    path = os.path.join(root, CARDS_DIR, 'cards.parquet')
    pq.write_table(table, path, compression='zstd')
    return path, table.num_rows, os.path.getsize(path)


def write_concepts(root, k=1000):
    rows = []
    with gzip.open(os.path.join(root, FIRST_DIR, 'concept_cards.jsonl.gz'), 'rt') as fh:
        for line in fh:
            rows.append(json.loads(line))
            if len(rows) == k:
                break
    out = ['# The 1,000 most needed concepts of the proof', '',
           'A concept is a definition of the proof that the statement of another declaration needs. One line per concept: '
           'its Lean name, its kind, how many declarations need it, and a plain-language description written by a model. '
           '`concept_cards.jsonl.gz` holds the first 20,000, each with a check of its description, and `concepts.csv.gz` all of them.', '',
           '| Concept | Kind | Declarations that need it | Description |', '|---|---|---|---|']
    for r in rows:
        gloss = ' '.join(str(r.get('gloss', '')).split()).replace('|', '/')
        out.append(f"| `{r['name']}` | {r['kind']} | {int(r['dependents']):,} | {gloss} |")
    path = os.path.join(root, FIRST_DIR, 'concepts_top1000.md')
    open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return path, len(rows)


LLMS = """# Gleaner

> Gleaner turns a large artifact written by an AI system into a searchable catalogue: for every theorem that can be stated with the public library alone, what it says in plain words, where it is, what must come along to reuse it, whether the public library already has it, and which applied fields rely on the fact. The case study is the Lean 4 proof of the Riemann Hypothesis released in November 2026: 1,062,453 declarations in its first release and 81,300 cards, one per standalone theorem, in its consolidated version.

This file says where things are. Every number of the case study is in the facts file, with its definition and source. To find a theorem, use the query tool or the search addresses below rather than reading the card file, which has 81,300 records.

## Addresses

- Paper: https://arxiv.org/abs/2612.18066 (Gleaner: A Searchable Catalogue of What a Large AI-Written Proof Leaves Behind)
- Code: https://github.com/gleaner-project/gleaner
- Catalogue of the case (cards, field pages, packs): https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards
- Tables of the first release (declarations, groups, concepts, main line, published results): https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core
- Search the cards over the web: `https://datasets-server.huggingface.co/search?dataset=gleaner-project/riemann-hypothesis-cards&config=default&split=train&query=<words>&offset=0&length=10`
- Filter the cards over the web: `https://datasets-server.huggingface.co/filter?dataset=gleaner-project/riemann-hypothesis-cards&config=default&split=train&where="proof_standalone"=true&offset=0&length=10`

## Which entry fits the question

- "Does the proof hold anything my field relies on?" (cryptography, control, coding theory, quantum computing and 26 more): the page of the field under `fields/`, first paragraph; then the pack of the field
- "Has this lemma already been proved, and can I use it in Lean?": `gleaner_query.py search`, then `statement`, then `gleaner_take.py`
- "My Lean project assumes a fact with `axiom` because Mathlib does not have it. Does the catalogue hold it?": `gleaner_axioms.py <folder of the project>`, then [the worked case](examples/close-an-axiom/README.md)
- "How does the proof reach its conclusion, and which published results does it use?": the main line and the named published results
- "Which facts does the proof need that the checks did not find in Mathlib?": `library_gaps.md`
- "What is a number of the paper, and how was it computed?": `facts.json`, or `gleaner_query.py fact <words>`
- "How is Gleaner different from search engines for Mathlib, from Lean Pool, or from the readable edition?": the section "How Gleaner relates to other resources" of the README

## Start here

- [The proof at a glance](results/ATLAS.md): one page on what the proof contains: its parts, its main line, its concepts, the areas of mathematics and the applied fields, with a link to every table

## Numbers

- [Facts](results/facts.json): every number of the paper with its unit, definition, numerator and denominator where it is a share, the file it was read from and the script that computed it
- [Run records](results/runs/): the cost of each step, the records of the runs, and the figures published by others that some facts are computed from

## Finding a theorem

- [Query tool](scripts/gleaner_query.py): `python scripts/gleaner_query.py search "<plain words>"`, `card <name or id>`, `fields`, `field <field>`, `fact <id or words>`, `published <words>`, `mainline`; no model, no graphics processor
- Lean statement of a card: `python scripts/gleaner_query.py statement <name or id>` fetches it from the source repository (the catalogue holds no source text). A search result carries `match`: when `good_match` is false, the catalogue probably does not hold the fact
- Take a theorem out with its proof: `python scripts/gleaner_take.py <address or folder of the source> <file> <line> --mathlib <built Mathlib>`
- [Axioms of a project](scripts/gleaner_axioms.py): `python scripts/gleaner_axioms.py <folder of a Lean project>` lists every fact that the project accepts as an `axiom` and the cards that match it
- [A worked case](examples/close-an-axiom/README.md): a machine-learning project replaces its only axiom by a theorem of the catalogue, and all 37 theorems then rest on the standard axioms of Lean alone; [the case in fixed fields](examples/close-an-axiom/case.json), [the theorem as a file to copy](examples/close-an-axiom/HadamardDiag.lean)
- [MCP server](scripts/gleaner_mcp.py): the same operations as tools for an agent (`search_cards`, `find_axioms`, `get_card`, `get_statement`, `list_fields`, `get_field`, `get_fact`, `list_tags`, `search_published`, `get_main_line`)
- [Card schema](results/riemann-hypothesis-alpoge-0ca81d6/schema.json): one sentence per field of a card
- [Cards as Parquet](results/riemann-hypothesis-alpoge-0ca81d6/cards.parquet): for SQL, the query language of databases
- [Cards as JSON lines](results/riemann-hypothesis-alpoge-0ca81d6/cards.jsonl.gz): the same records, one per line

## By field

- [Fields](results/riemann-hypothesis-alpoge-0ca81d6/fields/README.md): 30 applied fields; for each, the mathematical facts it relies on and the theorems that answer them
- [Field packs](results/riemann-hypothesis-alpoge-0ca81d6/fields/packs/README.md): for a question from a person of a field, read this first; then `<field>.needs.json` (the main results in plain language, every need with its answer) and `<field>.jsonl` (every theorem the screening connects to the field, with what is needed to judge it). A pack is a first screening and does not say what is new
- [Cryptography](results/riemann-hypothesis-alpoge-0ca81d6/fields/cryptography.md): an example of a field page
- [Every need with its best answer](results/riemann-hypothesis-alpoge-0ca81d6/tags/field_needs.csv): one row per need of every field profile: field, need, best answer (direct, special_case, tool or none) and how many theorems answer it
- [Field profiles](profiles): the lists of facts each field relies on, as versioned files that anyone can revise

## Tags

- [Object tags](results/riemann-hypothesis-alpoge-0ca81d6/tags/object_tags.csv): every base-library constant used as a tag and how many cards carry it
- [Library areas](results/riemann-hypothesis-alpoge-0ca81d6/tags/library_areas.csv): every area of the base library and how many cards carry it
- [Use tags](results/riemann-hypothesis-alpoge-0ca81d6/tags/use_tags.csv): every use tag: card, field, need, level, the answer of each judging model, and the reviewed answer where the Lean statement was read
- [Section hypotheses](results/riemann-hypothesis-alpoge-0ca81d6/audit/section_hypotheses.csv): the cards whose theorem takes a hypothesis from an `include` of its section

## What the proof introduces

- [Main line](results/riemann-hypothesis-first-release/main_line.md): what the main theorem cites, level by level; the first levels by name, each with a title; [descriptions](results/riemann-hypothesis-first-release/main_line_descriptions.json)
- [Named statements of published results](results/riemann-hypothesis-first-release/published/statements.md): the 460 propositions to which the proof gives a name, most of them results from the literature, each with a title, the authors when the name carries them, the area, and whether a theorem of the proof states it; [table](results/riemann-hypothesis-first-release/published/statements.csv), [descriptions](results/riemann-hypothesis-first-release/published/statements_described.json)
- [The 1,000 most needed concepts](results/riemann-hypothesis-first-release/concepts_top1000.md): one line each, with its class (a new name for a base-library object, or a construction of the proof) and a description
- [Core report](results/riemann-hypothesis-first-release/report.md): how many declarations are standalone, what the others need, groups and concepts

## If you release an artifact and want to run Gleaner on it

- [README](README.md): quick start; the core needs two tables, the declarations and the dependencies between them, and runs as one command without a model; the release checklist
- [Specification](docs/spec.md): the steps, their rules, inputs and outputs, and the requests sent to models

## Optional

- [Related work](docs/related-work.md)
- [A code-base case](results/agent-orchestrator-3028cff/report.md): the core on a TypeScript code base written by AI agents
- [Citation](CITATION.cff)
"""

AGENTS = """# Notes for agents working with this repository

Gleaner is a set of Python scripts with results on one case study, the Lean 4 proof of the Riemann Hypothesis. `llms.txt` lists the files and the web addresses of the data.

## Answering questions

- A number: `python scripts/gleaner_query.py fact <words>` or read `results/facts.json`. Each fact names its source file and the script that computed it. Quote the definition with the number, because many numbers are shares of a specific set.
- A theorem: `python scripts/gleaner_query.py search "<plain words>" -k 10`. The first call builds the index in a few seconds. A card gives the Lean name, a plain-language description, a link to the source line, what must come along, whether the checks found the fact in Mathlib, and the fields whose needs it answers. When `good_match` is false, say that the catalogue probably does not hold the fact.
- A field: `python scripts/gleaner_query.py field cryptography` lists the needs of the field and the theorems that answer them. For a longer conversation, read `fields/packs/README.md` and the two files of the field.
- The Lean statement of a card: `python scripts/gleaner_query.py statement <name>`. Give the reader the statement together with the description, because the descriptions and the field tags were written by language models.
- The axioms of a Lean project: `python scripts/gleaner_axioms.py <folder>` lists each fact that the project accepts without proof, with the cards that match it. The next section says what to do with a match.
- Novelty: the catalogue does not judge whether a result is new. It records whether the checks found the fact in Mathlib.

## Replacing an axiom of a Lean project by a theorem

`examples/close-an-axiom/` is a complete example: the theorem to copy, a script that repeats the case, and its result.

1. Run `python scripts/gleaner_axioms.py <folder of the project>`. If no card fits an axiom, search again with the fact in one sentence: `python scripts/gleaner_query.py search "<sentence>"`.
2. Read the Lean statement of the card with `python scripts/gleaner_query.py statement <id>` and compare it with the axiom: the same objects, the same hypotheses, the same conclusion.
3. Get a proof. `scripts/gleaner_take.py` takes the theorem out of the source with its proof. That version of the proof has no licence, so for a public project look for the same fact in `results/grh-lean-72fead1/standalone_statements.csv`, the readable edition under the Apache License 2.0, and keep its notice.
4. Replace `axiom` by `theorem` with the same name and statement, and prove it from the theorem you took. Keep the versions of Lean and Mathlib that the project pins; a lemma of Mathlib can have another name there.
5. Build the project and run `#print axioms` on its theorems before and after. Report both.

## Running

- Core on the example: `python scripts/gleaner_core.py examples/tiny/version.json examples/tiny/declarations.csv examples/tiny/edges.csv out` (needs duckdb, numpy and scipy; `pip install -r requirements.txt` installs them). The query tool needs only the Python standard library.
- Entry files: `python scripts/make_agent_files.py` (needs pyarrow for the Parquet file; `--no-parquet` skips it). It uses no model and fails if a quoted fact is no longer in its source document.
- Checks before a release: `python scripts/check_release.py` (no model, no network).
- MCP server: `python scripts/gleaner_mcp.py` (needs the `mcp` package), over standard input and output.

## Rules for changes

- The first release and the consolidated version of the proof have no licence. Public files hold names, locations, derived fields and our own descriptions, and never the source text of those versions.
- Results are written by scripts. Change the script and run it again; do not edit a result file by hand.
"""


def write_atlas(root, facts, tables, rows, n_cards):
    """results/ATLAS.md: the proof at a glance, one page that points to every table."""
    f = {x['id']: x for x in facts}
    ml, cc, tg = tables['main_line'], tables['concepts'], tables['tags']
    v = lambda k: f[k]['value']
    num = lambda k: f'{v(k):,}'
    out = ['# The proof at a glance', '',
           'One page on what the Lean 4 proof of the Riemann Hypothesis contains, as Gleaner found it. Every number is in '
           '`facts.json` with its definition and source; every table named here is a file that can be loaded and filtered.', '',
           '## Size', '',
           f'- First release: {num("first_release.declarations")} declarations ({num("first_release.theorems")} theorems, '
           f'{num("first_release.definitions")} definitions) and {num("first_release.dependencies")} dependencies between them.',
           f'- {v("standalone_theorem_share")}% of the theorems are standalone: the base library (Mathlib) is enough to state them. '
           f'{v("standalone_or_base_concepts_share")}% are standalone or need only concepts defined directly from the base library.',
           f'- Consolidated version: {num("consolidated.statements_checked")} theorem statements, of which {n_cards:,} are standalone; '
           'each of these has a card with a plain-language description.', '',
           '## Parts of the proof', '',
           'Top-level folders of the first release. `riemann-hypothesis-first-release/atlas/folders.csv` has the same columns for the '
           f'{ml["second_level_folders"]} folders of the second level.', '',
           '| Folder | Declarations | Theorems | Standalone theorems | Theorems on the main line |', '|---|---|---|---|---|']
    for k, s in sorted(ml['top_folders'].items(), key=lambda kv: -kv[1][0]):
        out.append(f'| {k} | {s[0]:,} | {s[1]:,} | {s[3]:,} | {s[4]:,} |')
    out += ['', '## Main line', '',
            f'Starting from the main theorem, the theorems cited level by level: {ml["levels"]} levels, {ml["theorems_on_the_main_line"]:,} '
            f'theorems ({v("main_line.theorem_share")}% of all). The first levels are listed by name in '
            '`riemann-hypothesis-first-release/main_line.md`.', '',
            '## Concepts', '',
            f'{num("concepts")} concepts (definitions that the statement of another declaration needs): {cc["all"]["abbreviation"]:,} are new names '
            f'for something the base library can already express, {cc["all"]["base"]:,} are other definitions built directly from the base '
            f'library, {cc["all"]["own"]:,} are built on the proof\'s own concepts. The 1,000 most needed are in '
            '`riemann-hypothesis-first-release/concepts_top1000.md`.', '',
            '## Standalone statements by area of mathematics', '',
            'Cards by top-level area of the base library; a card counts once in each area its statement touches. '
            '`riemann-hypothesis-alpoge-0ca81d6/tags/library_areas.csv` has the two-level areas and `object_tags.csv` the objects.', '',
            '| Area of the base library | Cards |', '|---|---|']
    out += [f'| {a} | {n:,} |' for a, n in tg['top_areas'][:14]]
    out += ['', '## Applied fields', '',
            f'{len(rows)} field profiles with {sum(r["needs"] for r in rows)} needs (mathematical facts a field relies on). Best answer per need, '
            f'both judging models agreeing, after the audit of section hypotheses and the reviewed answers: full statement {tg["needs_by_best_answer"].get("direct", 0)}, special case '
            f'{tg["needs_by_best_answer"].get("special_case", 0)}, a lemma used to prove or apply the fact {tg["needs_by_best_answer"].get("tool", 0)}, '
            f'no match found {tg["needs_by_best_answer"].get("none", 0)}. `riemann-hypothesis-alpoge-0ca81d6/tags/field_needs.csv` has one row per need.', '',
            '| Field | Needs | Full statement | Special case | Lemma | No match found |', '|---|---|---|---|---|---|']
    bf = tg['needs_by_field']
    out += [f'| {r["name"]} | {r["needs"]} | {bf[r["field"]].get("direct", 0)} | {bf[r["field"]].get("special_case", 0)} | '
            f'{bf[r["field"]].get("tool", 0)} | {bf[r["field"]].get("none", 0)} |'
            for r in sorted(rows, key=lambda r: (-bf[r['field']].get('direct', 0), -bf[r['field']].get('special_case', 0), r['name']))]
    psum = os.path.join(root, 'results', 'riemann-hypothesis-first-release', 'published', 'summary.json')
    if os.path.exists(psum):
        ps = json.load(open(psum))
        out += ['', '## Published results that the proof names', '',
                f'The namespace `{ps["namespace"]}` holds {ps["named_propositions"]} named propositions: each gives a name to a statement, '
                f'usually a result from the literature. For {ps["stated_as"]["exact"]} of them a theorem of the proof has exactly this statement, '
                f'{ps["stated_as"]["conclusion"]} more are the conclusion of a theorem with hypotheses, and a main result depends on '
                f'{ps["used_by_a_main_result"]}. `riemann-hypothesis-first-release/published/statements.md` lists them with a title, the authors '
                'when the name carries them, and the area; the folder `PublishedTheorems` has '
                f'{ps["folder_declarations"]:,} declarations in {ps["folder_subfolders"]} subfolders (`published/folders.csv`).']
    out += ['', '## Looking things up', '',
            '- `python scripts/gleaner_query.py search "<plain words>"` searches the cards and the needs of the fields.',
            '- `python scripts/gleaner_query.py fact <words>` returns a number with its definition and source.',
            '- `riemann-hypothesis-first-release/atlas/most_used_standalone.csv` lists the 500 standalone theorems that most declarations use.', '']
    open(os.path.join(root, 'results', 'ATLAS.md'), 'w', encoding='utf-8').write('\n'.join(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default='.')
    ap.add_argument('--no-parquet', action='store_true')
    args = ap.parse_args()
    root = args.root
    cards = read_cards(root)
    tables = make_open_tables.build(root, cards)
    facts, missing = build_facts(root, cards, tables)
    facts.append({'id': 'facts.count', 'value': len(facts) + 1, 'unit': 'facts', 'definition': 'Facts in this file, this one included.',
                  'source': 'results/facts.json', 'script': 'scripts/make_agent_files.py'})
    ids = [f['id'] for f in facts]
    assert len(ids) == len(set(ids)), 'duplicate fact ids'
    json.dump({'about': 'Headline numbers of the Gleaner case study on the Lean proof of the Riemann Hypothesis. '
                        'Each fact names the file it was read from; shares give numerator and denominator.',
               'facts': facts}, open(os.path.join(root, 'results', 'facts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    present = {n: sum(1 for c in cards if c.get(n) not in (None, '', [])) for n, _, _ in SCHEMA}
    json.dump({'title': 'Gleaner card', 'records': len(cards),
               'note': 'A field that does not apply to a card is absent from it. cards_with_field says on how many cards a field is present.',
               'fields': [{'name': n, 'type': t, 'definition': d, 'cards_with_field': present[n]} for n, t, d in SCHEMA],
               'parquet_only_fields': [{'name': n, 'type': t, 'definition': d} for n, t, d in PARQUET_EXTRA]},
              open(os.path.join(root, CARDS_DIR, 'schema.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    open(os.path.join(root, 'llms.txt'), 'w', encoding='utf-8').write(LLMS.replace('81,300', f'{len(cards):,}'))
    open(os.path.join(root, 'AGENTS.md'), 'w', encoding='utf-8').write(AGENTS)
    write_atlas(root, facts, tables, field_table(root), len(cards))
    print('facts:', len(facts), '| quoted facts not found in their source:', missing or 'none')
    print('needs by best answer:', tables['tags']['needs_by_best_answer'], '| concept classes:', tables['concepts']['all'])
    if not args.no_parquet:
        print('parquet:', *write_parquet(root, cards))


if __name__ == '__main__':
    main()
