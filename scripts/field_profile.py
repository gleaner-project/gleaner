"""Draft and review field profiles (input of field_bridge.py).

A field profile lists the mathematical facts that people in an applied field rely on. It does
not depend on any artifact, so one profile serves every catalogue. A profile is made in steps
that each leave a trace in the file:

  1. Seeds. The titles of the pages in the encyclopedia categories named for the field
     (Wikipedia), kept when the title reads like a result (theorem, lemma, inequality, ...).
  2. Draft. A model writes the needs from the scope of the field and the seeds. Every need
     names its source: the seed list, or a standard textbook or paper.
  3. Review. A model from another family checks every need (ok, reword, drop) and names
     important facts that are missing.
  4. People of the field review the result. This script does not do that step; the profile
     says so until it is done.

Usage:
    python field_profile.py draft <fields.json> <out dir> [--only ID ...] [--needs 25] [--stage draft|both]
    python field_profile.py review <profile.json>       (review an existing profile in place)

fields.json: [{"id", "name", "arxiv": [...], "scope", "wikipedia": [category titles]}]
The model calls go to an OpenAI-compatible endpoint (default: OpenRouter, key in OPENROUTER_API_KEY).
"""
import argparse
import concurrent.futures
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

DRAFTER, REVIEWER = 'google/gemini-4-hydrogen', 'anthropic/claude-sonnet-5.5'
ENDPOINT = 'https://openrouter.ai/api/v1/chat/completions'
RESULT_WORDS = re.compile(r'theorem|lemma|inequalit|identit|formula|bound|law\b|criterion|principle|duality|'
                          r'reciprocity|decomposition|classification|conjecture', re.I)

DRAFT = ('You write a field profile for catalogues of machine-checked mathematical results. A field profile lists the '
         'mathematical facts that people who work in an applied field rely on, so that a catalogue can be searched for them.\n'
         'The user message names the field, describes its scope, and lists named results taken from an encyclopedia\'s '
         'categories for the field. The list may hold items that are not mathematical facts; ignore those.\n'
         'Write {n} needs. Each need is one mathematical fact: a theorem, an identity, an inequality or a classification, '
         'stated in one or two sentences with its hypotheses and its conclusion, precisely enough that a mathematician could '
         'check whether a given theorem states it. Use the words of the field where the field has its own. Cover the '
         'mathematics the field uses most, across its areas. Include named results from the list where they are central to '
         'the field, and facts that have no name. Do not include algorithms, definitions, conjectures, open problems, '
         'hardness assumptions or empirical laws. Do not choose a fact because it is likely to be in some library. '
         'Write formulas in plain text, without LaTeX and without backslashes.\n'
         'Answer with JSON only: {{"needs": [{{"id": "<a letter for the area and a number, such as A1>", "area": "<two to '
         'four words>", "need": "<the fact>", "source": "<list, when it is a named result from the list; otherwise a '
         'standard textbook or paper: author and short title>"}}]}}.')
REVIEW = ('You review a field profile: a list of mathematical facts that people who work in an applied field are said to '
          'rely on. The user message names the field, its scope, and the needs.\n'
          'For every need give a verdict. ok: the statement is mathematically correct and the field uses it. reword: it is '
          'used in the field but stated wrongly or imprecisely; give the corrected statement. drop: it is not a mathematical '
          'fact, it is false, the field does not use it, or it repeats another need.\n'
          'Then name up to 5 important mathematical facts of the field that the list lacks.\n'
          'Answer with JSON only: {"reviews": [{"id": "<id>", "verdict": "ok" | "reword" | "drop", "need": "<the corrected '
          'statement, only for reword>", "reason": "<at most 15 words, only for reword and drop>"}], "missing": [{"area": '
          '"<two to four words>", "need": "<the fact>", "source": "<textbook or paper>"}]}.')


def ask(model, system, user, max_tokens=16000):
    body = {'model': model, 'temperature': 0, 'max_tokens': max_tokens, 'usage': {'include': True},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    body['reasoning'] = {'effort': 'low'}   # without a limit, some models spend the whole budget on reasoning
    last = ''
    for attempt in range(1):
        try:
            req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ['OPENROUTER_API_KEY'], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=150).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            cost = (r.get('usage') or {}).get('cost') or 0
            text = text[text.find('{'): text.rfind('}') + 1]
            try:
                return json.loads(text), cost
            except json.JSONDecodeError:
                # formulas written with backslashes are not valid JSON escapes: double them
                try:
                    return json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', text)), cost
                except json.JSONDecodeError:
                    return {'error': 'the answer is not valid JSON; finish reason ' + str(r['choices'][0].get('finish_reason'))
                            + '; start: ' + text[:200]}, cost
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            last = f'HTTP {e.code}'; time.sleep(3 + 3 * attempt)
        except Exception as e:  # noqa: BLE001
            last = type(e).__name__; time.sleep(2)
    return {'error': last}, 0


def seeds(categories):
    """Result-like page titles of the named Wikipedia categories; the categories that exist."""
    titles, found = [], []
    for cat in categories:
        url = ('https://en.wikipedia.org/w/api.php?action=query&list=categorymembers&cmnamespace=0&cmlimit=200&format=json'
               '&cmtitle=' + urllib.parse.quote('Category:' + cat))
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'gleaner-field-profile/0.1'})
            members = json.loads(urllib.request.urlopen(req, timeout=30).read()).get('query', {}).get('categorymembers', [])
        except Exception:  # noqa: BLE001
            members = []
        if members:
            found.append(cat)
            titles += [m['title'] for m in members if RESULT_WORDS.search(m['title'])]
    return sorted(set(titles))[:80], found


def review_needs(field_name, scope, needs):
    listing = '\n'.join(f"{n['id']} [{n['area']}] {n['need']}" for n in needs)
    answer, cost = ask(REVIEWER, REVIEW, f'FIELD: {field_name}\nSCOPE: {scope}\n\nNEEDS\n{listing}')
    if 'error' in answer:
        return needs, cost, 'review failed: ' + answer['error']
    verdicts = {r.get('id'): r for r in answer.get('reviews', [])}
    out, counts = [], {'ok': 0, 'reword': 0, 'drop': 0, 'added': 0, 'not reviewed': 0}
    for n in needs:
        v = verdicts.get(n['id'])
        if not v:
            counts['not reviewed'] += 1; out.append(n); continue
        verdict = v.get('verdict')
        if verdict == 'drop':
            counts['drop'] += 1; continue
        if verdict == 'reword' and v.get('need'):
            n = dict(n, need=v['need'], review={'verdict': 'reworded', 'reason': v.get('reason', ''), 'before': n['need']})
            counts['reword'] += 1
        else:
            n = dict(n, review={'verdict': 'ok'}); counts['ok'] += 1
        out.append(n)
    for i, m in enumerate(answer.get('missing', []), 1):
        if m.get('need'):
            out.append({'id': f'R{i}', 'area': m.get('area', ''), 'need': m['need'], 'source': m.get('source', ''),
                        'review': {'verdict': 'added by the reviewer'}})
            counts['added'] += 1
    return out, cost, counts


def draft_one(field, n_needs, out_dir, stage):
    """Draft, then review. The draft is kept in <id>.draft.json, so that a run can stop between the two."""
    draft_path = os.path.join(out_dir, field['id'] + '.draft.json')
    cost = 0.0
    if os.path.exists(draft_path):
        draft = json.load(open(draft_path))
    else:
        titles, found = seeds(field.get('wikipedia', []))
        user = (f"FIELD: {field['name']}\nSCOPE: {field['scope']}\n\nNAMED RESULTS FROM THE ENCYCLOPEDIA\n"
                + ('\n'.join(titles) if titles else '(none found)'))
        answer, cost = ask(DRAFTER, DRAFT.format(n=n_needs), user)
        if 'error' in answer or not answer.get('needs'):
            return None, cost, 'draft failed: ' + str(answer.get('error', 'no needs'))
        draft = {'needs': [n for n in answer['needs'] if n.get('need')], 'seeds': {'categories': found, 'titles': len(titles)}}
        json.dump(draft, open(draft_path, 'w'), ensure_ascii=False, indent=1)
    if stage == 'draft':
        return None, cost, f"drafted {len(draft['needs'])} needs"
    needs, cost2, counts = review_needs(field['name'], field['scope'], draft['needs'])
    if isinstance(counts, str):
        return None, cost + cost2, counts
    profile = {'field': field['id'], 'name': field['name'], 'arxiv': field.get('arxiv', []), 'scope': field['scope'],
               'version': '0.1',
               'written_by': f'drafted by {DRAFTER}, reviewed by {REVIEWER}',
               'seeds': draft['seeds'], 'review': counts, 'needs': needs}
    return profile, cost + cost2, counts


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='command', required=True)
    d = sub.add_parser('draft'); d.add_argument('fields'); d.add_argument('out'); d.add_argument('--only', nargs='*')
    d.add_argument('--needs', type=int, default=25)
    d.add_argument('--stage', choices=['draft', 'both'], default='both')
    r = sub.add_parser('review'); r.add_argument('profile')
    args = ap.parse_args()
    if args.command == 'review':
        p = json.load(open(args.profile))
        needs, cost, counts = review_needs(p.get('name', p['field']), p.get('scope', ''), p['needs'])
        p['needs'], p['review'] = needs, counts
        p['written_by'] = p.get('written_by', '') + f'; reviewed by {REVIEWER}'
        json.dump(p, open(args.profile, 'w'), ensure_ascii=False, indent=1)
        print(args.profile, counts, f'cost ${cost:.3f}')
        return
    fields = [f for f in json.load(open(args.fields)) if not args.only or f['id'] in args.only]
    os.makedirs(args.out, exist_ok=True)
    todo = [f for f in fields if not os.path.exists(os.path.join(args.out, f['id'] + '.json'))]
    total = 0.0
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for field, (profile, cost, counts) in zip(todo, pool.map(lambda f: draft_one(f, args.needs, args.out, args.stage), todo)):
            total += cost
            if profile:
                json.dump(profile, open(os.path.join(args.out, field['id'] + '.json'), 'w'), ensure_ascii=False, indent=1)
            print(f"{field['id']:28s} {counts}", flush=True)
    print(f'{len(todo)} fields processed; cost ${total:.2f}')


if __name__ == '__main__':
    main()
