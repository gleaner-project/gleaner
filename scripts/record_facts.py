"""Facts for the paper's numbers that come from run records, from figures of others, and from counts over the
data that the rest of make_agent_files.py does not compute. Called by make_agent_files.build_facts. No model
is used, and nothing here reads source text.

Every fact names the file it was read from. Values that are computed from other facts (shares, products,
sums) also name the script, and their definition says how they were computed.
"""
import collections
import csv
import glob
import gzip
import json
import math
import os

CARDS_DIR = 'results/riemann-hypothesis-alpoge-0ca81d6'
FIRST_DIR = 'results/riemann-hypothesis-first-release'
CODE_DIR = 'results/agent-orchestrator-3028cff'
RUNS = 'results/runs'
ME = 'scripts/record_facts.py'
RANK = {'full statement': 3, 'special case': 2, 'lemma only': 1, 'nothing found': 0}


def wilson(k, n, z=1.96):
    """95% Wilson score interval for k successes in n trials, in percent."""
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(100 * max(0.0, c - h), 1), round(100 * min(1.0, c + h), 1)


def add_all(root, cards, facts, add, share, quoted):
    def J(path):
        return json.load(open(os.path.join(root, path), encoding='utf-8'))

    def has(path):
        return os.path.exists(os.path.join(root, path))

    def value(fid):
        return next(f['value'] for f in facts if f['id'] == fid)

    # Source of the first release and of the code case
    p = FIRST_DIR + '/source_counts.json'
    if has(p):
        s = J(p)
        add('first_release.lean_files', s['lean_files'], 'files', 'Lean source files of the first release.', p, 'scripts/count_source.py')
        add('first_release.lines', s['lines'], 'lines', 'Lines of the Lean source files of the first release.', p, 'scripts/count_source.py')
        add('first_release.comments', s['documentation_comments'] + s['module_documentation'] + s['other_block_comments']
            + s['lines_with_a_line_comment'], 'comments', 'Comments of any kind (documentation comments, module documentation, '
            'block comments and line comments) in the Lean source files of the first release.', p, 'scripts/count_source.py')
    p = CODE_DIR + '/source_counts.json'
    if has(p):
        s = J(p)
        add('code_case.source_files', s['source_files'], 'files', 'Source files of the code case that the core reads.', p)
        add('code_case.lines', s['lines'], 'lines', 'Lines of those source files.', p)

    # Consolidated version and cards
    p = CARDS_DIR + '/audit/section_hypotheses_summary.json'
    if has(p):
        s = J(p)
        add('consolidated.source_files', s['source_files_read'], 'files', 'Lean source files of the consolidated version.', p,
            'scripts/audit_section_hypotheses.py')
        share('consolidated.statements_passing_share', s['cards'], value('consolidated.statements_checked'), 'Theorem statements '
              'of the consolidated version that still compile with every definition of the proof removed, out of all its theorem '
              'statements.', p, 'scripts/compile_check_statements.py')
    names = collections.Counter(c['name'] for c in cards)
    csrc = CARDS_DIR + '/cards.jsonl.gz'
    add('cards.named_main', names['main'], 'cards', 'Cards whose theorem is named main.', csrc)
    add('cards.named_goal1', names['goal1'], 'cards', 'Cards whose theorem is named goal1.', csrc)
    fails = sum(1 for c in cards if c.get('proof_standalone') is False)
    noresult = sum(1 for c in cards if 'proof_standalone' in c and c.get('proof_standalone') is None)
    add('proof_put_back.fails', fails, 'cards', 'Cards whose theorem does not compile with its own proof against the base library alone.',
        csrc, 'scripts/proof_check.py')
    add('proof_put_back.no_result', noresult, 'cards', 'Cards for which putting the proof back gave no result.', csrc, 'scripts/proof_check.py')
    add('proof_put_back.not_standalone_or_no_result', len(cards) - sum(1 for c in cards if c.get('proof_standalone') is True), 'cards',
        'Cards whose proof is not shown to need only the base library: the proof fails or gave no result.', csrc, 'scripts/proof_check.py')
    p = CARDS_DIR + '/duplicate_statements.json'
    if has(p):
        d = J(p)
        add('duplicates.cards', d['cards_in_such_groups'], 'cards', 'Cards whose statement is word for word the statement of another card, '
            'after removing the name of the theorem and normalising white space.', p, 'scripts/duplicate_statements.py')
        add('duplicates.groups', d['groups_of_identical_statements'], 'groups', 'Groups of cards with the same statement.', p,
            'scripts/duplicate_statements.py')
        add('duplicates.largest_group', d['largest_group'], 'cards', 'Cards in the largest such group.', p, 'scripts/duplicate_statements.py')

    # Reuse checks: intervals and sizes
    p = CARDS_DIR + '/reuse_checks.json'
    if has(p):
        r = J(p)
        a = r['compile_alone']
        lo, hi = wilson(a['compile'], a['sample'])
        add('compile_alone.interval_low', lo, 'percent', f'Lower end of the 95% Wilson interval for the share of theorems that compile alone, '
            f'from {a["compile"]} of {a["sample"]}.', p, ME)
        t = r['take_out']
        k, n = t['of_these_compile'], t['theorems_taken_one_by_one']
        lo, hi = wilson(k, n)
        add('take_out.interval_low', lo, 'percent', f'Lower end of the 95% Wilson interval for the share of theorems that compile after the '
            f'script takes them out, from {k} of {n}.', p, ME)
        add('take_out.interval_high', hi, 'percent', 'Upper end of that interval.', p, ME)
        add('take_out.theorems_in_files', t['theorems_in_these_files'], 'theorems', 'Theorems in the files whose theorems were taken out together.',
            p, 'scripts/gleaner_take.py')
        add('take_out.attempts_on_fresh_sample', n + t['files_taken_whole'], 'attempts', 'Theorems taken out one by one and files taken out '
            'whole on the fresh sample.', p, 'scripts/gleaner_take.py')
        add('take_out.successes_on_fresh_sample', k + t['files_that_compile'], 'attempts', 'Of these, attempts whose result compiles.', p,
            'scripts/gleaner_take.py')
        if 'take_out_third_sample' in r:
            t3 = r['take_out_third_sample']
            lo3, hi3 = wilson(t3['of_these_compile'], t3['theorems_taken_one_by_one'])
            add('take_out_third_sample.interval_low', lo3, 'percent', 'Lower end of the 95% Wilson interval for the share of theorems that compile '
                f'after the script takes them out, on the third sample, from {t3["of_these_compile"]} of {t3["theorems_taken_one_by_one"]}.', p, ME)
            add('take_out_third_sample.theorems_in_files', t3['theorems_in_these_files'], 'theorems',
                'Theorems in the files of the third sample whose theorems were taken out together.', p, 'scripts/gleaner_take.py')

    # Deeper lookup in the base library
    p = RUNS + '/library_lookup_runs.json'
    if has(p):
        d = J(p)
        add('library_lookup.first_run_cards', d['first_run']['cards'], 'cards', 'Cards in the first run of the deeper lookup (Claude Sonnet 5.5).', p)
        add('library_lookup.first_run_compiles', d['first_run']['proof_compiles'], 'cards', 'Of these, cards whose short proof compiled.', p)
        add('library_lookup.first_run_cost_usd', d['first_run']['cost_usd'], 'US dollars', 'Cost of the first run.', p)
        add('library_lookup.second_run_cards', d['second_run']['cards_asked'], 'cards', 'Cards in the second run of the deeper lookup '
            '(GPT-6.2 Sol).', p)
        add('library_lookup.second_run_answered', d['second_run']['cards_with_an_answer'], 'cards', 'Of these, cards with an answer.', p)
        add('library_lookup.second_run_compiles', d['second_run']['proof_compiles'], 'cards', 'Of these, cards whose short proof compiled.', p)
        add('library_lookup.certified_in_both_runs', d['certified_in_both_runs'], 'cards', 'Cards certified in both runs.', p)
        add('library_lookup.certified_in_second_run_only', d['certified_in_second_run_only'], 'cards', 'Cards certified in the second run only.', p)
        add('library_lookup.certified_in_first_run_only', d['certified_in_first_run_only'], 'cards', 'Cards certified in the first run only.', p)
    p = CARDS_DIR + '/tags/library_lookup.csv'
    status = {}
    if has(p):
        rows = list(csv.DictReader(open(os.path.join(root, p), encoding='utf-8')))
        for r in rows:
            if r['certified_by_a_compiled_proof'] == 'True':
                status[r['card_id']] = 'certified'
            elif not r['library_declaration']:
                status[r['card_id']] = 'none'
            elif r['declaration_exists_in_current_mathlib'] == 'True':
                status[r['card_id']] = 'pointer'
            else:
                status[r['card_id']] = 'name not found'
        cnt = collections.Counter(status.values())
        add('library_lookup.not_certified', len(rows) - cnt['certified'], 'cards', 'Cards of the deeper lookup that no compiled proof certified.', p)
        add('library_lookup.name_not_found', cnt['name not found'], 'cards', 'Cards for which the model named a declaration of the base library '
            'that was not found in the current Mathlib or could not be looked up there, and no compiled proof certified the card.', p)
        overlap = {c['id']: c.get('overlap') for c in cards}
        add('library_lookup.certified_found_by_checks', sum(1 for k, v in status.items() if v == 'certified'
                                                            and overlap.get(k) in ('in library', 'trivial')), 'cards',
            'Certified cards that the checks on all cards (library search, one step of automation) had already found.', p)

    # How the list of theorems not found in the base library is formed
    p = CARDS_DIR + '/tags/library_gaps.csv'
    if has(p):
        rows = list(csv.DictReader(open(os.path.join(root, p), encoding='utf-8')))
        nf = [c for c in cards if c.get('overlap') == 'not found by checks']
        cert = sum(1 for c in nf if c.get('library_match'))
        listed = sum(int(r['copies']) for r in rows)
        add('library_gaps.cards_not_found_by_checks', len(nf), 'cards', 'Cards that neither library search nor one step of automation proved '
            'from the base library.', csrc, 'scripts/overlap_check.py')
        add('library_gaps.certified_left_out', cert, 'cards', 'Of these, cards that the deeper lookup certified; they are left out of the list.',
            csrc, 'scripts/make_library_gaps.py')
        add('library_gaps.cards_matched_to_first_release', listed, 'cards', 'Of the rest, cards matched by name to a theorem of the first '
            'release, whose use counts the list needs.', p, 'scripts/make_library_gaps.py')
        add('library_gaps.cards_not_matched', len(nf) - cert - listed, 'cards', 'Cards of the rest that could not be matched by name to a '
            'theorem of the first release, and so have no use count.', p, ME)

    # Theorems not found in the base library: the most used topological facts about adeles
    p = CARDS_DIR + '/tags/library_gaps.csv'
    if has(p):
        gaps = {}
        for r in csv.DictReader(open(os.path.join(root, p), encoding='utf-8')):
            gaps[r['name']] = max(gaps.get(r['name'], 0), int(r['used_by']))
        for nm in ('t2Space_adeleRing_numberField', 'secondCountable_adele', 'locallyCompact_adele'):
            if nm in gaps:
                add('library_gaps.used_by.' + nm, gaps[nm], 'declarations', f'Declarations of the first release that use {nm}, a theorem '
                    'that the checks did not find in the base library.', p, 'scripts/make_library_gaps.py')

    # Needs of the fields, per field, and the reading in which one small model is enough
    packs = CARDS_DIR + '/fields/packs'
    if has(packs):
        per = collections.defaultdict(collections.Counter)
        loose = collections.Counter()
        for f in sorted(glob.glob(os.path.join(root, packs, '*.needs.json'))):
            d = json.load(open(f, encoding='utf-8'))
            for x in d['needs']:
                per[d['field']][x['answer']] += 1
                loose[x['answer_if_one_model_is_enough']] += 1
        src = packs + '/<field>.needs.json'
        anyfile = sorted(glob.glob(os.path.join(root, packs, '*.needs.json')))[0][len(root) + 1:].replace(os.sep, '/')
        for fld, c in sorted(per.items()):
            for key, fid in (('full statement', 'full_statement'), ('special case', 'special_case'), ('lemma only', 'lemma_only'),
                             ('no match found', 'nothing')):
                add(f'field.{fld}.{fid}', c[key], 'needs', f'Needs of the field {fld} whose best answer is "{key}".',
                    anyfile.rsplit('/', 1)[0] + f'/{fld}.needs.json', 'scripts/make_field_packs.py')
        add('fields_with_a_full_statement', sum(1 for c in per.values() if c['full statement']), 'fields',
            'Fields with at least one need whose best answer is a full statement.', anyfile, 'scripts/make_field_packs.py')
        add('fields_without_full_or_special', sum(1 for c in per.values() if not c['full statement'] and not c['special case']), 'fields',
            'Fields with no need answered by a full statement or a special case.', anyfile, 'scripts/make_field_packs.py')
        for key, fid in (('full statement', 'full_statement'), ('special case', 'special_case'), ('lemma only', 'lemma_only'),
                         ('no match found', 'nothing')):
            add('field_needs.one_model_enough.' + fid, loose[key], 'needs', f'Needs whose best answer is "{key}" when acceptance by one of '
                'the two small models suffices and the pairs judged again are left out.', anyfile, 'scripts/make_field_packs.py')
        records = [json.loads(line) for f in sorted(glob.glob(os.path.join(root, packs, '*.jsonl')))
                   if not f.endswith('.route.jsonl') for line in open(f, encoding='utf-8')]
        add('packs.records', len(records), 'records', 'Records of the 30 field packs (one per pair of a need and a theorem).', packs, 'scripts/make_field_packs.py')
        add('packs.count', len(glob.glob(os.path.join(root, packs, '*.needs.json'))), 'packs', 'Field packs.', packs, 'scripts/make_field_packs.py')
        if status:
            best = {}
            for r in records:
                if r['answer_for_the_need'] == 'full statement' and r['relation'] == 'full statement':
                    key = (r['field'], r['need'])
                    st = status.get(r['card'], 'not looked up')
                    order = ['certified', 'pointer', 'name not found', 'none', 'not looked up']
                    if key not in best or order.index(st) < order.index(best[key]):
                        best[key] = st
            c = collections.Counter(best.values())
            for st, fid in (('certified', 'certified'), ('pointer', 'pointer'), ('name not found', 'name_not_found')):
                add('full_statement_needs.lookup.' + fid, c[st], 'needs', f'Needs with a full statement whose best deeper lookup result is '
                    f'"{st}".', packs, ME)
            add('full_statement_needs.lookup.nothing', c['none'] + c['not looked up'], 'needs', 'Needs with a full statement for which '
                'neither run of the deeper lookup found anything.', packs, ME)

    # Route of the proof
    p = FIRST_DIR + '/published/field_links_summary.json'
    if has(p):
        s = J(p)
        for fld, v in sorted(s['fields'].items()):
            add(f'field.{fld}.route_results', v['both_models']['result'], 'links', f'Links of the route of the proof to the field {fld}, named by '
                'both models, in which the item gives a result the field uses.', p, 'scripts/route_fields.py')
            add(f'field.{fld}.route_theory', v['both_models']['theory'], 'links', f'Such links to the field {fld} in which the item belongs to '
                'theory the field relies on.', p, 'scripts/route_fields.py')
        add('route.models_cost_usd', s['cost_usd'], 'US dollars', 'Cost of asking the models about the route of the proof.', p, 'scripts/route_fields.py')
    p = FIRST_DIR + '/published/field_links.csv'
    if has(p):
        both = [r for r in csv.DictReader(open(os.path.join(root, p), encoding='utf-8')) if r['named_by'] == 'both models']
        kinds = collections.Counter(r['kind'] for r in both)
        for k, fid in (('published result that the proof relies on', 'published'), ('theorem on the main line of the proof', 'main_line'),
                       ('definition that the proof introduces', 'definitions')):
            add('route.links_by_kind.' + fid, kinds[k], 'links', f'Links named by both models whose item is a {k}.', p, 'scripts/route_fields.py')
        add('route.published_results_with_a_link', len({r['statement'] for r in both if r['kind'].startswith('published')}), 'results',
            'Distinct published results with at least one link named by both models.', p, 'scripts/route_fields.py')

    # Named published results
    p = FIRST_DIR + '/published/summary.json'
    if has(p):
        s = J(p)
        used = s['stated_as_and_used_by_a_main_result']
        for k in ('exact', 'conclusion'):
            add('published.used_by_a_main_result.' + k, used[k], 'results', f'Named published results used by a main result, whose '
                f'theorem in the proof is of kind "{k}".', p, 'scripts/published_statements.py')
    p = FIRST_DIR + '/published/statements_described.json'
    if has(p):
        st = J(p)['statements']
        add('published.named_after_a_person_or_theorem', sum(1 for x in st if x.get('named_after')), 'results', 'Named published results '
            'whose name contains the name of an author or of a theorem.', p, 'scripts/published_statements.py')

    # Main line
    p = FIRST_DIR + '/main_line.json'
    if has(p):
        m = J(p)
        per_level = m['theorems_per_level']
        widest = max(range(len(per_level)), key=lambda i: per_level[i])
        add('main_line.theorems_on_levels_0_to_5', sum(per_level[:6]), 'theorems', 'Theorems on levels 0 to 5 of the main line.', p, 'scripts/gleaner_core.py')
        add('main_line.theorems_on_level_6', per_level[6], 'theorems', 'Theorems on level 6 of the main line.', p, 'scripts/gleaner_core.py')
        add('main_line.widest_level', widest, 'level', 'The level of the main line with the most theorems.', p, 'scripts/gleaner_core.py')
        add('main_line.theorems_on_widest_level', per_level[widest], 'theorems', 'Theorems on that level.', p, 'scripts/gleaner_core.py')
        add('main_line.levels_counted_from_0', len(per_level), 'levels', 'Levels of the main line, numbered from 0.', p, 'scripts/gleaner_core.py')
    p = FIRST_DIR + '/main_line_descriptions.json'
    if has(p):
        th = J(p)['theorems']
        add('main_line.described_theorems', len(th), 'theorems', 'Theorems on levels 0 to 6 of the main line that have a description.', p,
            'scripts/describe_main_line.py')
        add('main_line.level_6_from_the_literature', sum(1 for t in th if t['level'] == 6 and 'iterature' in t['name'] + t['module']), 'theorems',
            'Theorems on level 6 whose name or module refers to the literature: given propositions from the literature, they derive a named '
            'published result.', p)

    # Checks of the needs and the referee
    add('needs_check.one_model_flags', value('needs_check.needs_with_two_answers')
        - next(f['numerator'] for f in facts if f['id'] == 'needs_check.both_correct_share')
        - next(f['numerator'] for f in facts if f['id'] == 'needs_check.both_flag_share'), 'needs',
        'Needs with two answers for which exactly one of the two stronger models found a problem.', CARDS_DIR + '/fields/checks', 'scripts/check_needs.py')
    cdir = os.path.join(root, CARDS_DIR, 'fields', 'checks')
    if os.path.isdir(cdir):
        answers = collections.Counter()
        for f in glob.glob(os.path.join(cdir, '*.jsonl')):
            fld = os.path.basename(f)[:-6]
            for line in open(f, encoding='utf-8'):
                if line.strip():
                    x = json.loads(line)
                    if x.get('verdict') in ('correct', 'imprecise', 'incorrect'):
                        answers[(fld, x['need'])] += 1
        needs = [(r['field'], r['need']) for r in csv.DictReader(open(os.path.join(root, CARDS_DIR, 'tags', 'field_needs.csv'), encoding='utf-8'))]
        add('needs_check.needs_with_one_answer', sum(1 for k in needs if answers[k] == 1), 'needs', 'Needs for which only one of the two '
            'stronger models gave a verdict that could be read.', CARDS_DIR + '/fields/checks', 'scripts/check_needs.py')
        add('needs_check.needs_without_answer', sum(1 for k in needs if answers[k] == 0), 'needs', 'Needs for which neither stronger model '
            'gave a verdict that could be read.', CARDS_DIR + '/fields/checks', 'scripts/check_needs.py')
    p = CARDS_DIR + '/corrections.csv'
    if has(p):
        add('corrections.records', len(list(csv.DictReader(open(os.path.join(root, p), encoding='utf-8')))), 'records',
            'Records in the file of corrections.', p)

    p = CARDS_DIR + '/tags/referee_answers.jsonl'
    if has(p):
        ref = [json.loads(line) for line in open(os.path.join(root, p), encoding='utf-8') if line.strip()]
        kinds = collections.Counter(r['kind'] for r in ref)
        rel = collections.Counter((r['kind'], r['relation']) for r in ref)
        add('referee.cost_usd', round(sum(r.get('cost_usd') or 0 for r in ref), 2), 'US dollars', 'Cost of judging the pairs in doubt again.', p,
            'scripts/referee.py')
        for k, kid in (('one model only', 'one_model_only'), ('need restated', 'need_restated')):
            add(f'referee.{kid}', kinds[k], 'pairs', f'Pairs judged again of kind "{k}".', p, 'scripts/referee.py')
            for r_, rid in (('direct', 'full_statement'), ('special_case', 'special_case'), ('tool', 'lemma_only'), ('unrelated', 'unrelated')):
                add(f'referee.{kid}.{rid}', rel[(k, r_)], 'pairs', f'Of the pairs of kind "{k}", those judged "{r_}".', p, 'scripts/referee.py')

    # Agents
    p = 'results/agent_test/summary.json'
    if has(p):
        for r in J(p)['rows']:
            m = r['model'].split('/')[-1]
            fid = f'agent_test.{m}.{r["condition"]}.{r["questions"]}'
            add(fid + '.correct', r['correct'], 'questions', f'Questions of kind {r["questions"]} that {m} answered correctly, given '
                f'{r["condition"]}, out of {r["runs"]}.', p, 'scripts/agent_reading_test.py')
            add(fid + '.cost_per_question_usd', round(r['cost_usd'] / r['runs'], 4), 'US dollars', 'Cost per question of that run.', p,
                'scripts/agent_reading_test.py')
            add(fid + '.wrong', r['wrong'], 'questions', f'Questions of kind {r["questions"]} that {m} answered wrongly, given '
                f'{r["condition"]}, out of {r["runs"]}.', p, 'scripts/agent_reading_test.py')

    p = 'results/agent_lookup_test/summary.json'
    if has(p):
        me = 'scripts/agent_lookup_test.py'
        what = {'catalogue': 'the catalogue with its query tools', 'source': 'the Lean source with a search tool'}
        for r in J(p)['rows']:
            m, w, n = r['model'].split('/')[-1], what[r['condition']], r['questions']
            fid = f'agent_lookup.{m}.{r["condition"]}'
            add(fid + '.correct', r['correct'], 'questions', f'Of {n} theorems drawn at random and described in a sentence, those for which {m}, '
                f'given {w}, names a theorem that states the fact.', p, me)
            add(fid + '.correct_interval_low', r['correct_interval_95'][0], 'percent', 'Lower end of the 95% interval of that share.', p, me)
            add(fid + '.correct_interval_high', r['correct_interval_95'][1], 'percent', 'Upper end of that interval.', p, me)
            add(fid + '.not_found', r['answered_not_found'], 'questions', f'Questions for which {m}, given {w}, answers that it found none.', p, me)
            add(fid + '.wrong', r['wrong'], 'questions', f'Questions for which {m}, given {w}, names another theorem or gives no answer within '
                'its turns.', p, me)
            add(fid + '.tool_calls_per_question', r['tool_calls_per_question'], 'calls', f'Searches and reads per question of {m}, given {w}.', p, me)
            add(fid + '.cost_per_question_usd', r['cost_usd_per_question'], 'US dollars', f'Cost per question of {m}, given {w}.', p, me)

    p = 'results/usefulness_test/summary.json'
    if has(p):
        me = 'scripts/usefulness_test.py'
        for r in J(p)['rows']:
            m, g = r['model'].split('/')[-1], r['facts_have']
            fid = f'usefulness.{g.replace(" ", "_")}.{m}'
            what = f'Of {r["facts"]} facts of applied fields for which the catalogue has a {g}'
            add(fid + '.proved_with', r['proved_with'], 'facts', f'{what}, those that {m} proves in Lean with the theorem of the catalogue.', p, me)
            add(fid + '.proved_without', r['proved_without'], 'facts', f'{what}, those that {m} proves in Lean with Mathlib alone.', p, me)
            add(fid + '.only_with', len(r['proved_only_with']), 'facts', f'{what}, those that {m} proves only with the theorem.', p, me)
            add(fid + '.only_without', len(r['proved_only_without']), 'facts', f'{what}, those that {m} proves only without it.', p, me)
            add(fid + '.p', r['mcnemar_exact_p'], 'p value', 'Exact McNemar test on these pairs.', p, me)
    p = 'results/usefulness_test/repeats_summary.json'
    if has(p):
        r, me = J(p), 'scripts/usefulness_repeats.py'
        m, n, fid = r['model'].split('/')[-1], r['runs_per_fact_and_condition'], 'usefulness.repeats'
        for c, words in (('with', 'with the theorem of the catalogue'), ('without', 'with Mathlib alone')):
            what = f'{m} proves each of the {r["difference"]["facts"]} facts with a full statement {n} times {words}'
            add(f'{fid}.runs_proved_{c}', r['runs_that_prove_the_fact'][c], 'runs', f'{what}: runs that succeed, of {r["runs"][c]}.', p, me)
            add(f'{fid}.share_{c}', r['share_percent'][c], 'percent', f'{what}: share of the runs that succeed.', p, me)
            add(f'{fid}.at_least_once_{c}', r['facts_proved_at_least_once'][c], 'facts', f'{what}: facts proved in at least one run.', p, me)
            add(f'{fid}.every_time_{c}', r['facts_proved_every_time'][c], 'facts', f'{what}: facts proved in every run.', p, me)
            add(f'{fid}.cost_{c}', r['cost_usd'][c], 'US dollars', f'{what}: cost of the runs.', p, me)
        d = r['difference']
        add(f'{fid}.difference', d['mean_difference_points'], 'percentage points', 'Mean over the facts of the share of runs that succeed with the '
            'theorem minus the share with Mathlib alone.', p, me)
        add(f'{fid}.difference_low', d['interval_95_points'][0], 'percentage points', 'Lower end of its 95% bootstrap interval over the facts.', p, me)
        add(f'{fid}.difference_high', d['interval_95_points'][1], 'percentage points', 'Upper end of its 95% bootstrap interval over the facts.', p, me)
        add(f'{fid}.p', d['sign_flip_p'], 'p value', 'Two-sided sign-flip test on these differences.', p, me)
        add(f'{fid}.cost_saved', round(100 * (1 - r['cost_usd']['with'] / r['cost_usd']['without'])), 'percent', 'Cost of the runs with the theorem, '
            'compared with the runs with Mathlib alone: how much less.', p, me)

    p, me = 'examples/close-an-axiom/result.json', 'examples/close-an-axiom/reproduce.py'
    if has(p):
        r = J(p)
        what = f'Theorems of the Lean project of arXiv:2607.13612 ({r["project"]}, commit {r["commit"]})'
        add('case.close_an_axiom.theorems', r['theorems_of_the_project'], 'theorems', f'{what} that its own audit lists.', p, me)
        for k, words in (('before', 'with its axiom'), ('after', 'with the theorem in place of the axiom')):
            add(f'case.close_an_axiom.standard_axioms_alone_{k}', r['rest_on_the_standard_axioms_alone'][k], 'theorems',
                f'{what} that rest on the three standard axioms of Lean alone, {words}.', p, me)

    # Proving again: classes, measured costs, extrapolation, 200 people
    p, q = FIRST_DIR + '/reprove_classes.json', RUNS + '/reprove_measured.json'
    if has(p) and has(q):
        k, mz = J(p), J(q)
        for cls, fid in (('standalone_proof_needs_only_base_library', 'base_only'), ('standalone_proof_uses_content_of_the_proof', 'uses_content'),
                         ('published_theorems_folder_proof_set_at_most_3000', 'published_folder')):
            add(f'reprove.{fid}.theorems', k[cls]['theorems'], 'theorems', f'Theorems of the class {cls}.', p, 'scripts/reprove_classes.py')
            add(f'reprove.{fid}.lines_median', k[cls]['lines_median'], 'lines', 'Median of the lines to rewrite.', p, 'scripts/reprove_classes.py')
            add(f'reprove.{fid}.lines_mean', k[cls]['lines_mean'], 'lines', 'Mean of the lines to rewrite.', p, 'scripts/reprove_classes.py')
        big = k['proof_set_larger_than_3000']
        add('reprove.large.theorems', big['theorems'], 'theorems', 'Theorems whose proof set has more than 3,000 declarations.', p, 'scripts/reprove_classes.py')
        add('reprove.large.lines_per_declaration', big['lines_per_declaration_of_the_first_release'], 'lines', 'Lines per declaration of the '
            'first release.', p, 'scripts/reprove_classes.py')
        add('reprove.large.lines_at_least', big['lines_at_least'], 'lines', 'Lower bound of the lines to rewrite for such a theorem: 3,000 '
            'declarations times the lines per declaration.', p, 'scripts/reprove_classes.py')
        add('reprove.published_folder.theorems_left_out', value('published.folder_theorems') - k['published_theorems_folder_proof_set_at_most_3000']['theorems'],
            'theorems', 'Theorems of the folder PublishedTheorems whose proof set has more than 3,000 declarations.', p, ME)
        both = k['standalone_proof_needs_only_base_library']['theorems'] + k['standalone_proof_uses_content_of_the_proof']['theorems']
        add('reprove.standalone_in_measured_classes', both, 'theorems', 'Standalone theorems in the two measured classes together.', p, ME)
        alone = J(FIRST_DIR + '/summary.json')['theorems_standalone']
        add('reprove.standalone_with_large_proof_set', alone - both, 'theorems', 'Standalone theorems whose proof set has more than 3,000 '
            'declarations; they are counted with the theorems of the class proof_set_larger_than_3000.', p, ME)
        for cls in ('A', 'B'):
            d = mz[cls]
            fid = 'reprove.measured.' + ('base_only' if cls == 'A' else 'uses_content')
            add(fid + '.sample', d['statements'], 'theorems', 'Theorems drawn at random and given to the models.', q)
            add(fid + '.proved', d['solved'], 'theorems', 'Of these, theorems proved within 4 attempts.', q)
            add(fid + '.proved_interval_low', round(100 * d['solved_share_ci95'][0]), 'percent', 'Lower end of the 95% interval of the share proved.', q)
            add(fid + '.proved_interval_high', round(100 * d['solved_share_ci95'][1]), 'percent', 'Upper end of that interval.', q)
            add(fid + '.mean_usd', d['mean'], 'US dollars', 'Mean cost per theorem given.', q)
            add(fid + '.mean_interval_low_usd', d['ci95_of_mean'][0], 'US dollars', 'Lower end of the 95% interval of the mean.', q)
            add(fid + '.mean_interval_high_usd', d['ci95_of_mean'][1], 'US dollars', 'Upper end of that interval.', q)
            add(fid + '.median_usd', d['median'], 'US dollars', 'Median cost per theorem given.', q)
            add(fid + '.per_proved_usd', d['per_solved'], 'US dollars', 'Total cost divided by the theorems proved.', q)
        per_line = mz['cost_per_line_of_a_proved_proof']['A']
        add('reprove.cost_per_line_usd', per_line, 'US dollars', 'Cost per line of a proved proof (easiest class).', q)
        pub = k['published_theorems_folder_proof_set_at_most_3000']
        add('reprove.published_folder.median_usd', round(pub['lines_median'] * per_line, 2), 'US dollars', 'Extrapolated median cost: median '
            'lines to rewrite times the cost per line.', p, ME)
        add('reprove.published_folder.mean_usd', round(pub['lines_mean'] * per_line, 1), 'US dollars', 'Extrapolated mean cost: mean lines to '
            'rewrite times the cost per line.', p, ME)
        large = big['lines_at_least'] * per_line
        add('reprove.large.at_least_usd', round(large), 'US dollars', 'Extrapolated lower bound of the cost of one such theorem: the lower bound '
            'of lines times the cost per line.', p, ME)
        lookup = None
        if has('results/agent_lookup_test/summary.json'):
            lookup = round(max(r['cost_usd_per_question'] for r in J('results/agent_lookup_test/summary.json')['rows'] if r['condition'] == 'catalogue'), 4)
        people = 200
        rows = [('lookup', lookup), ('reprove_base_only', mz['A']['mean']), ('reprove_uses_content', mz['B']['mean']),
                ('reprove_published_folder', round(pub['lines_mean'] * per_line, 1)), ('reprove_large_at_least', round(large))]
        for fid, each in rows:
            if each is not None:
                add(f'people_{people}.{fid}_usd', round(people * each, 2), 'US dollars', f'{people} people each spending {each} US dollars.', q, ME)

    # Costs of building the catalogue
    p = RUNS + '/costs.json'
    if has(p):
        c = J(p)
        total = 0.0
        for r in c['rows']:
            add('cost.' + r['id'], r['subtotal'], 'US dollars', f'Cost of the step "{r["step"]}".', p)
            if 'price_per_unit' in r:
                add('cost.' + r['id'] + '.per_unit', r['price_per_unit'], 'US dollars', f'Cost per {r["unit"]} of that step.', p)
            for key in ('price_per_unit_cards', 'price_per_unit_concepts'):
                if key in r:
                    add('cost.' + r['id'] + '.' + key, r[key], 'US dollars', f'Cost per {r["unit"]} of that step, {key.split("_")[-1]}.', p)
            total += r['subtotal']
        add('cost.total', round(total, 1), 'US dollars', 'Cost of building the whole catalogue: the sum of the steps.', p, ME)
        strong = sum(r['subtotal'] for r in c['rows'] if r['id'] in ('tag_check_needs', 'tag_referee', 'tag_referee_counted', 'tag_route'))
        add('cost.stronger_models', round(strong, 1), 'US dollars', 'Cost of the steps with the stronger models: checking the sentences, '
            'judging pairs again and the route of the proof.', p, ME)
        add(f'people_200.each_builds_the_catalogue_usd', round(200 * round(total)), 'US dollars', '200 people who each build the catalogue.', p, ME)

    # Electricity
    p, x = RUNS + '/energy_estimate.json', FIRST_DIR + '/source_counts.json'
    if has(p) and has(x):
        i = J(p)['inputs']
        lines = J(x)['lines']
        mwh_per_tok = {k: i['agent_record_kwh' + s] / i['agent_record_output_tokens'] * 1e6 for k, s in
                       (('central', ''), ('low', '_low'), ('high', '_high'))}  # milliwatt-hours per output token
        text_only = i['query_wh'] / i['query_output_tokens'] * 1e3
        add('energy.mwh_per_output_token', round(mwh_per_tok['central'], 1), 'milliwatt-hours', 'Total electricity per output token of an agent '
            'at work: 170 kilowatt-hours divided by 12.8 million output tokens.', p, ME)
        add('energy.mwh_per_output_token_low', round(mwh_per_tok['low'], 1), 'milliwatt-hours', 'Low end of that value.', p, ME)
        add('energy.mwh_per_output_token_high', round(mwh_per_tok['high'], 1), 'milliwatt-hours', 'High end of that value.', p, ME)
        add('energy.text_generation_mwh_per_output_token', round(text_only, 2), 'milliwatt-hours', 'Electricity of text generation alone per '
            'output token: 0.31 watt-hours divided by 300 output tokens.', p, ME)
        ratio = i['c_compiler_cost_usd'] / (i['c_compiler_output_tokens'] / 1e6 * i['list_price_usd_per_million_output_tokens'])
        add('energy.c_compiler_cost_ratio', round(ratio, 1), 'ratio', 'Total cost of the C compiler work over the cost of its output tokens.', p, ME)
        add('energy.c_compiler_mwh_per_output_token', round(ratio * text_only, 1), 'milliwatt-hours', 'That ratio times the electricity of text '
            'generation per output token.', p, ME)
        for s in ('low', 'high'):
            add(f'energy.physics_mwh_per_output_token_{s}', round(i['physics_cost_ratio_' + s] * text_only, 1), 'milliwatt-hours',
                f'The cost ratio of the physics computation ({s} end) times the electricity of text generation per output token.', p, ME)
        flt_per_line = i['flt_output_tokens'] / i['flt_lines']
        final_per_line = i['rh_tokens_of_final_files'] / lines
        add('energy.flt_tokens_per_line', round(flt_per_line), 'tokens', "Output tokens per kept line of the formalisation of Fermat's Last Theorem.", p, ME)
        add('energy.rh_tokens_per_line_of_final_files', round(final_per_line), 'tokens', 'Tokens per line of the final files of the proof.', p, ME)
        add('energy.flt_tokens_over_final_text', round(flt_per_line / final_per_line), 'ratio', "Tokens of the work on Fermat's Last Theorem over "
            'the tokens of its final text, at the tokens per line of the final files of this proof.', p, ME)
        scen = {'flt_tokens_per_line': lines * flt_per_line,
                'flt_output_rate': i['flt_output_tokens'] / i['flt_days'] * i['rh_timeline_days'],
                'navier_stokes_tokens': i['navier_stokes_output_tokens']}
        hh = i['us_household_kwh_per_year'] / 1000
        add('energy.us_household_mwh_per_year', hh, 'megawatt-hours', 'Electricity of an average US household in one year.', p, ME)
        for sid, tok in scen.items():
            mwh = tok * mwh_per_tok['central'] / 1e9
            add(f'energy.{sid}.output_tokens_billion', round(tok / 1e9, 2), 'billion tokens', f'Output tokens of the scenario {sid}.', p, ME)
            add(f'energy.{sid}.mwh', round(mwh, 1), 'megawatt-hours', f'Electricity of the scenario {sid} at the central value.', p, ME)
            add(f'energy.{sid}.mwh_low', round(tok * mwh_per_tok['low'] / 1e9, 1), 'megawatt-hours', 'Its low end.', p, ME)
            add(f'energy.{sid}.mwh_high', round(tok * mwh_per_tok['high'] / 1e9, 1), 'megawatt-hours', 'Its high end.', p, ME)
            add(f'energy.{sid}.households', round(mwh / hh, 1), 'households', 'US households that use as much electricity in one year.', p, ME)
        add('energy.flt_tokens_per_line.text_generation_only_mwh', round(scen['flt_tokens_per_line'] * text_only / 1e9, 1), 'megawatt-hours',
            'The first scenario counting text generation alone.', p, ME)
        add('energy.gleaner_descriptions_kwh', round(i['gleaner_description_output_tokens'] * text_only / 1e6, 1), 'kilowatt-hours',
            'Electricity of writing the descriptions of Gleaner, counting text generation alone.', p, ME)
        add('energy.gleaner_descriptions_kwh_per_query', round(i['gleaner_descriptions'] * i['query_wh'] / 1000, 1), 'kilowatt-hours',
            'The same at 0.31 watt-hours per query.', p, ME)
        add('energy.gleaner_output_tokens_per_query', round(i['gleaner_description_output_tokens'] / i['gleaner_descriptions']), 'tokens',
            'Output tokens per description of Gleaner.', p, ME)
        add('energy.gleaner_description_output_tokens_million', i['gleaner_description_output_tokens'] / 1e6, 'million tokens',
            'Output tokens of the descriptions of Gleaner.', p)

    # Other run records
    p = RUNS + '/overlap_time_budget.json'
    if has(p):
        d = J(p)
        add('overlap.cards_over_time_budget', d['cards_over_budget_in_the_first_run'], 'cards', 'Cards for which an automation step of the '
            'overlap check exceeded its time budget in the first run.', p)
        add('overlap.run_again', d['run_again_with_four_times_the_budget'], 'cards', 'Cards run again with four times the budget.', p)
        add('overlap.still_over_budget', d['still_over_budget'], 'cards', 'Of these, cards still over the budget.', p)
    p = RUNS + '/description_rewrite_test.json'
    if has(p):
        d = J(p)
        for k in ('concept', 'card'):
            add(f'rewrite_test.{k}.passes_when_checked_again', d[k]['old_passes_on_second_check'], 'descriptions', f'Failed {k} descriptions '
                'that pass when checked again unchanged, of 100.', p)
            add(f'rewrite_test.{k}.passes_after_rewriting', d[k]['new_passes_both'], 'descriptions', f'Failed {k} descriptions that pass after '
                'one rewrite, of 100.', p)
            add(f'rewrite_test.{k}.faithful_after_rewriting', d[k]['new_faithful'], 'descriptions', 'Of these, descriptions judged faithful after the rewrite.', p)
            add(f'rewrite_test.{k}.not_faithful_before', d[k]['old_not_faithful'], 'descriptions', 'Of the 100, descriptions judged not faithful at first.', p)
        add('rewrite_test.passes_when_checked_again', d['concept']['old_passes_on_second_check'] + d['card']['old_passes_on_second_check'],
            'descriptions', 'Of the 200, descriptions that pass when checked again unchanged.', p, ME)
        add('rewrite_test.passes_after_rewriting', d['concept']['new_passes_both'] + d['card']['new_passes_both'], 'descriptions',
            'Of the 200, descriptions that pass after one rewrite.', p, ME)

    p = RUNS + '/description_sample_check.json'
    if has(p):
        d = J(p)
        judged = f"Judged by {d['judge']} against the statement with its conditions."
        share('descriptions.sample_faithful_share', d['all_cards']['faithful'], d['all_cards']['n'],
              'Descriptions of a random sample of the cards that are faithful to the statement. ' + judged, p, 'scripts/describe_with_conditions.py')
        k, o = d['cards_that_use_conditions_written_earlier'], d['other_cards']
        add('descriptions.cards_with_conditions_written_earlier', k['cards'], 'cards', 'Cards whose theorem uses variables or assumptions that '
            'its file declares before it.', p, 'scripts/describe_with_conditions.py')
        for key, x, what in (('with_conditions', k, 'cards whose theorem uses conditions written earlier'), ('other', o, 'the other cards')):
            share(f'descriptions.{key}.faithful_before_share', x['faithful_before'], x['n'], f'Random sample of {what}: descriptions of version 1.0.0, '
                  'written without the conditions, that are faithful. ' + judged, p)
            share(f'descriptions.{key}.faithful_after_share', x['faithful_after'], x['n'], 'The same cards: descriptions written with the '
                  'conditions by a stronger model that are faithful. ' + judged, p)

    p = RUNS + '/source_check_vs_graph.json'
    if has(p):
        d = J(p)
        n = d['matched_statements']
        add('source_check.matched_statements', n, 'statements', 'Statements matched by name between the sample of the consolidated version '
            'checked from source and the dependency graph of the first release.', p)
        share('source_check.agreement_share', d['both_standalone'] + d['both_not_standalone'], n, 'Of these, statements for which the check '
              'from source and the dependency graph agree on whether the statement is standalone.', p, ME)

    p = RUNS + '/bridge_full_statements.json'
    if has(p):
        d = J(p)
        for k, desc in (('needs', 'Needs whose best answer is a full statement; for each a Lean bridge was attempted.'),
                        ('bridge_compiles', 'Of these, needs for which a bridge compiles: a Lean statement of the need, proved from the '
                                            'theorem of the card (given as a hypothesis) and the base library.'),
                        ('bridge_compiles_using_card', 'Of these, needs whose bridge uses the theorem of the proof.'),
                        ('bridge_compiles_without_card', 'Of these, needs whose bridge does not use the theorem of the proof: the base '
                                                         'library alone proves the Lean statement.'),
                        ('no_bridge', 'Needs for which no bridge compiled within three attempts per card and two cards per need.'),
                        ('faithful_and_compiles', 'Needs whose bridge compiles and whose Lean statement a second model judged faithful to '
                                                  'the sentence of the need.'),
                        ('faithful_and_compiles_using_card', 'Of these, needs whose bridge uses the theorem of the proof.')):
            add('bridge.' + k, d[k], 'needs', desc, p, 'scripts/bridge_full_statements.py')
        add('bridge.judged_weaker', d['judgement_of_the_formal_statement'].get('weaker', 0), 'needs', 'Needs whose bridge compiles and '
            'whose Lean statement the second model judged weaker than the sentence.', p, 'scripts/bridge_full_statements.py')
        total = d['cost_usd_writer'] + d['cost_usd_writer_first_round_estimated'] + d['cost_usd_judge']
        add('bridge.cost_usd', round(total, 1), 'US dollars', 'Cost of the bridge check: the writing model, with its first round estimated '
            'at list price, and the judging model.', p, ME)

    # Figures of others
    p = RUNS + '/external_figures.json'
    if has(p):
        for x in J(p)['figures']:
            add('external.' + x['id'], x['value'], x['unit'], x['what'] + f' (published by others; source {x["source"]}: {x["where"]}).', p)
