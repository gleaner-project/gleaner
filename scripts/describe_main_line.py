"""Describe the theorems on the first levels of the main line in plain language. This step calls a model.

The main line (main_line.json, written by make_open_tables.py) lists by name the theorems that the main
theorem reaches in its first levels. Their statements use the proof's own concepts, so the model gets, for
each theorem: its statement, the module it is in, and the plain-language descriptions of those concepts of
the proof that occur in the statement and are among the described concepts (concept_cards.jsonl.gz).

The statements are read from the source repository at the recorded commit and are not stored: the first
release has no licence, so this script writes only names, our titles and our descriptions.

Usage:
    python scripts/describe_main_line.py [--model anthropic/claude-haiku-5.5] [--source-base URL]

Writes results/riemann-hypothesis-first-release/main_line_descriptions.json and adds the titles to main_line.md.
"""
import argparse
import concurrent.futures
import csv
import gzip
import json
import os
import re
import time
import urllib.request

BASE = 'results/riemann-hypothesis-first-release'
TASK = ("The user message gives a theorem from a large Lean 4 proof of the Riemann Hypothesis: the module it is in, its "
        "statement, and plain-language descriptions of some of the proof's own concepts that occur in the statement. "
        "Answer with a JSON object with two fields. \"title\": what the theorem establishes, in at most 12 words, as a "
        "mathematician would name it. \"description\": one or two sentences, at most 70 words, giving the hypotheses and "
        "the conclusion in ordinary mathematical language. Do not use Lean identifiers. If the statement uses a concept "
        "whose meaning you are not given and cannot infer from its type, say in the description that the statement "
        "involves a construction of the proof, rather than guessing what it is. Do not add facts that the statement "
        "does not contain. Answer with the JSON object only.")


def fetch(url, tries=3):
    for i in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=30).read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(1 + i)
    return None


def statement_of(text, start, end):
    """The declaration from its first line up to the `:=` that starts the proof (at most 6,000 characters)."""
    body = '\n'.join(text.split('\n')[start - 1:end])
    m = re.search(r':=\s*(by\b|fun\b|\n|$)', body)
    return (body[:m.start()] if m else body)[:6000].strip()


def ask(args, user):
    body = {'model': args.model, 'temperature': 0, 'max_tokens': 400, 'usage': {'include': True}, 'reasoning': {'enabled': False},
            'messages': [{'role': 'system', 'content': TASK}, {'role': 'user', 'content': user}]}
    for attempt in range(3):
        try:
            req = urllib.request.Request(args.endpoint, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ[args.key_env], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=70).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            return json.loads(text[text.find('{'): text.rfind('}') + 1]), (r.get('usage') or {}).get('cost') or 0
        except Exception:  # noqa: BLE001
            time.sleep(2 + 2 * attempt)
    return None, 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--model', default='anthropic/claude-haiku-5.5')
    ap.add_argument('--source-base', default='https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/original')
    ap.add_argument('--endpoint', default='https://openrouter.ai/api/v1/chat/completions')
    ap.add_argument('--key-env', default='OPENROUTER_API_KEY')
    args = ap.parse_args()
    csv.field_size_limit(10 ** 9)
    line = json.load(open(os.path.join(BASE, 'main_line.json')))
    wanted = {s['name']: s for s in line['first_levels']}
    lines = {}
    with gzip.open(os.path.join(BASE, 'entries.csv.gz'), 'rt') as fh:
        for row in csv.DictReader(fh):
            if row['name'] in wanted:
                lines[row['name']] = (row['module'], int(row['start_line']), int(row['end_line']))
    glosses, short = {}, {}
    with gzip.open(os.path.join(BASE, 'concept_cards.jsonl.gz'), 'rt') as fh:
        for raw in fh:
            c = json.loads(raw)
            if not c.get('gloss'):
                continue
            glosses[c['name']] = c['gloss']
            short.setdefault(c['name'].split('.')[-1], []).append(c['name'])

    def one(name):
        module, start, end = lines[name]
        text = None
        for prefix in ('', 'src/'):
            text = fetch(f"{args.source_base}/{prefix}{module.replace('.', '/')}.lean")
            if text:
                break
        if not text:
            return name, None, 0, 'source not found'
        stmt = statement_of(text, start, end)
        found = []
        for ident in dict.fromkeys(re.findall(r"[A-Za-z_][A-Za-z0-9_.']*", stmt)):
            full = ident if ident in glosses else (short.get(ident.split('.')[-1]) or [None])[0] if len(short.get(ident.split('.')[-1], [])) == 1 else None
            if full and full not in found:
                found.append(full)
        context = '\n'.join(f'- {n.split(".")[-1]}: {glosses[n][:300]}' for n in found[:14])
        user = f'MODULE: {module}\n\nSTATEMENT:\n{stmt}\n\nCONCEPTS OF THE PROOF THAT OCCUR IN IT:\n{context or "(none of the described concepts)"}'
        answer, cost = ask(args, user)
        return name, answer, cost, len(found)

    out, total = [], 0.0
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for name, answer, cost, note in pool.map(one, list(wanted)):
            total += cost
            s = wanted[name]
            rec = {'level': s['level'], 'name': name, 'module': s['module'], 'model': args.model}
            if answer:
                rec.update(title=str(answer.get('title', '')).strip(), description=str(answer.get('description', '')).strip(), described_concepts_given=note)
            else:
                rec['error'] = note if isinstance(note, str) else 'no answer'
            out.append(rec)
    json.dump({'about': 'Titles and descriptions of the theorems on the first levels of the main line, written by a model from the '
                        'statement and from descriptions of the concepts in it. They have not been checked by a person.',
               'theorems': out}, open(os.path.join(BASE, 'main_line_descriptions.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    titles = {r['name']: r.get('title', '') for r in out}
    path = os.path.join(BASE, 'main_line.md')
    md = open(path, encoding='utf-8').read().split('\n')
    new = []
    for ln in md:
        if ln.startswith('| Level | Theorem |') and 'In short' not in ln:
            ln = ln.replace('| Theorem |', '| Theorem | In short (written by a model, not checked by a person) |')
        elif ln.startswith('|---|---|') and len(ln.split('|')) == 8:
            ln = ln + '---|'
        else:
            m = re.match(r'\| (\d+) \| `(.+?)` \|', ln)
            if m and m.group(2) in titles and ln.count('|') == 7:
                ln = ln.replace(f'`{m.group(2)}` |', f'`{m.group(2)}` | {titles[m.group(2)].replace("|", "/")} |', 1)
        new.append(ln)
    open(path, 'w', encoding='utf-8').write('\n'.join(new))
    print('described', sum('title' in r for r in out), 'of', len(out), '| cost', round(total, 4))


if __name__ == '__main__':
    main()
