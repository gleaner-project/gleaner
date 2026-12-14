"""Apply the audit of section hypotheses to the card file. With --describe this step calls a model.

audit_section_hypotheses.py lists the cards whose theorem takes a hypothesis from an `include` of its section.
This script does two things with that list:

    removes   the cards whose included hypothesis is stated with a definition of the project: these theorems
              are not standalone, so they are not cards (they are kept in audit/removed_cards.csv);
    rewrites  the description of the other listed cards, giving the model the statement together with the
              included hypotheses, and records the names of these hypotheses on the card (`section_hypotheses`).

The sources are read from the repository at the commit of the cards and are not stored.

Usage:
    python scripts/apply_section_audit.py [--describe] [--cache FILE]
        [--cards results/riemann-hypothesis-alpoge-0ca81d6]
        [--source-base https://raw.githubusercontent.com/<owner>/<repo>/<commit>/src]
"""
import argparse
import concurrent.futures
import csv
import gzip
import json
import os
import re
import time
import urllib.parse
import urllib.request

import audit_section_hypotheses as audit

TASK = ("The user message gives a Lean 4 theorem that uses only the Mathlib library: its statement, the hypotheses that Lean "
        "adds to it from the section it is in (the lines of the statement do not show them), and the declarations of the "
        "variables of the section. Write a plain-language description of what the theorem states, as a mathematician would "
        "state it in a paper: the hypotheses, including the ones from the section, and the conclusion. One to three English "
        "sentences, at most about 80 words. Use ordinary mathematical words and, where natural, simple inline formulas; do "
        "not use Lean identifiers, do not mention Lean, the theorem's name, type classes or coercions. If the meaning of an "
        "object is not clear, describe it by its type. Do not add facts that the statement does not contain. Plain text "
        "without dollar signs. Answer with the description only.")
WORD = re.compile(r"[A-Za-z_Ͱ-Ͽ][A-Za-z0-9_'Ͱ-Ͽ₀-ₜ]*")


def fetch(url):
    for i in range(3):
        try:
            return urllib.request.urlopen(url, timeout=40).read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(1 + i)
    return None


def ask(args, user):
    body = {'model': args.model, 'temperature': 0, 'max_tokens': 300, 'usage': {'include': True}, 'reasoning': {'enabled': False},
            'messages': [{'role': 'system', 'content': TASK}, {'role': 'user', 'content': user}]}
    for attempt in range(3):
        try:
            req = urllib.request.Request(args.endpoint, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ[args.key_env], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=70).read())
            u = r.get('usage') or {}
            return (r['choices'][0]['message'].get('content') or '').strip(), u.get('cost') or 0, u.get('prompt_tokens') or 0, u.get('completion_tokens') or 0
        except Exception:  # noqa: BLE001
            time.sleep(2 + 2 * attempt)
    return '', 0, 0, 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cards', default='results/riemann-hypothesis-alpoge-0ca81d6')
    ap.add_argument('--source-base', default='https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/'
                                             '0ca81d6329f57a9987329221c974350bdc370e4d/src')
    ap.add_argument('--describe', action='store_true')
    ap.add_argument('--cache', default='')
    ap.add_argument('--model', default='anthropic/claude-haiku-5.5')
    ap.add_argument('--endpoint', default='https://openrouter.ai/api/v1/chat/completions')
    ap.add_argument('--key-env', default='OPENROUTER_API_KEY')
    args = ap.parse_args()
    rows = list(csv.DictReader(open(os.path.join(args.cards, 'audit', 'section_hypotheses.csv'), encoding='utf-8')))
    tied = {r['id']: r for r in rows if r['tied_to_the_proof']}
    hidden = {r['id']: r for r in rows if not r['tied_to_the_proof']}
    path = os.path.join(args.cards, 'cards.jsonl.gz')
    with gzip.open(path, 'rt') as fh:
        cards = [json.loads(line) for line in fh if line.strip()]
    done = {}
    if args.cache and os.path.exists(args.cache):
        done = {json.loads(line)['id']: json.loads(line) for line in open(args.cache, encoding='utf-8')}
    cost = tin = tout = 0
    if args.describe:
        todo = [c for c in cards if c['id'] in hidden and c['id'] not in done]
        files = sorted({c['file'] for c in todo})
        with concurrent.futures.ThreadPoolExecutor(12) as pool:
            source = dict(zip(files, pool.map(lambda f: fetch(args.source_base + '/' + urllib.parse.quote(f)), files)))

        def one(c):
            text = source.get(c['file'])
            if not text:
                return c['id'], '', 0, 0, 0
            line = int(c['line_start'])
            found, _ = audit.scan(c['file'], text, [line])
            if line not in found:
                return c['id'], '', 0, 0, 0
            included, _, _, _, raw = found[line]
            body = '\n'.join(text.split('\n')[line - 1:line + 60])
            m = re.search(r':=\s*(by\b|fun\b|\n|$)|\n\s*\|', body)
            statement = ' '.join((body[:m.start()] if m else body).split())[:4000]
            names = set(WORD.findall(statement + ' ' + ' '.join(t for _, t in included)))
            blocks = [b for b in raw if names & set(WORD.findall(b))]
            user = ('STATEMENT:\n' + statement + '\n\nHYPOTHESES FROM THE SECTION:\n' + '\n'.join(f'- {x} : {t}' for x, t in included)
                    + '\n\nVARIABLES OF THE SECTION:\n' + '\n'.join(blocks)[:3000])
            return (c['id'],) + ask(args, user)

        out = open(args.cache, 'a', encoding='utf-8') if args.cache else None
        with concurrent.futures.ThreadPoolExecutor(16) as pool:
            for cid, gloss, c_, i_, o_ in pool.map(one, todo):
                cost, tin, tout = cost + c_, tin + i_, tout + o_
                if gloss:
                    done[cid] = {'id': cid, 'gloss': gloss}
                    if out:
                        out.write(json.dumps(done[cid], ensure_ascii=False) + '\n')
                        out.flush()
    kept, removed, rewritten = [], [], 0
    for c in cards:
        if c['id'] in tied:
            removed.append({'id': c['id'], 'name': c['name'], 'hypotheses': tied[c['id']]['tied_to_the_proof']})
            continue
        if c['id'] in hidden:
            c['section_hypotheses'] = hidden[c['id']]['included'].split()
            if c['id'] in done:
                c['gloss'] = done[c['id']]['gloss']
                rewritten += 1
        kept.append(c)
    with open(os.path.join(args.cards, 'audit', 'removed_cards.csv'), 'a' if os.path.exists(os.path.join(args.cards, 'audit', 'removed_cards.csv')) else 'w',
              newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['id', 'name', 'hypotheses'])
        if fh.tell() == 0:
            w.writeheader()
        w.writerows(removed)
    with gzip.open(path, 'wt', encoding='utf-8') as fh:
        for c in kept:
            fh.write(json.dumps(c, ensure_ascii=False) + '\n')
    print(json.dumps({'cards_before': len(cards), 'removed': len(removed), 'cards_after': len(kept), 'with_section_hypotheses': sum(1 for c in kept if c.get('section_hypotheses')),
                      'descriptions_rewritten': rewritten, 'model_cost_usd': round(cost, 4), 'input_tokens': tin, 'output_tokens': tout}))


if __name__ == '__main__':
    main()
