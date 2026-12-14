"""Field and use tags from two independent sources (the model part of step 4, tag).

Each model reads the description of a unit and its object tags, and chooses a primary field,
up to two further fields and up to two uses from fixed vocabularies. A tag that both models
give gets level 1; a tag that one model gives gets level 2. All tags are kept.

Usage:
    python tag_fields.py <descriptions.jsonl> <out.jsonl> [--objects FILE]
                         [--models M1 M2] [--reasoning JSON JSON] [--seconds N]

descriptions.jsonl has one {"id", "gloss"} per line (the output of describe.py).
--objects is a JSON-lines file with {"id", "object_tags": [...]}; without it the models see
the description alone. The script can be run again until nothing is left.
Output, one line per unit:
    {"id", "field": [{"tag", "level", "sources"}], "use": [{"tag", "level", "sources", "reasons"}],
     "primary": {model: tag}}
"""
import argparse
import concurrent.futures
import json
import os
import time
import urllib.error
import urllib.request

FIELDS = ('AC Commutative Algebra; AG Algebraic Geometry; AP Analysis of PDEs; AT Algebraic Topology; '
          'CA Classical Analysis and ODEs; CO Combinatorics; CT Category Theory; CV Complex Variables; '
          'DG Differential Geometry; DS Dynamical Systems; FA Functional Analysis; GN General Topology; '
          'GR Group Theory; GT Geometric Topology; IT Information Theory; KT K-Theory and Homology; '
          'LO Logic; MG Metric Geometry; MP Mathematical Physics; NA Numerical Analysis; NT Number Theory; '
          'OA Operator Algebras; OC Optimization and Control; PR Probability; QA Quantum Algebra; '
          'RA Rings and Algebras; RT Representation Theory; SG Symplectic Geometry; SP Spectral Theory; '
          'ST Statistics Theory; GM General Mathematics')
USES = ('cryptography; coding theory; signal processing; optimization; control theory; machine learning; statistics; '
        'physics; computational geometry and graphics; numerical computing; algorithms and combinatorial computing; '
        'formal verification; none')
TASK = ('You label a mathematical statement for a catalogue. Input: a plain-language description of a theorem and the '
        'library notions it mentions.\n'
        'Choose from fixed lists only.\n'
        f'FIELDS (arXiv math categories): {FIELDS}.\nUSES: {USES}.\n'
        'Answer with JSON only: {"primary": "<one FIELDS code>", "secondary": [<zero to two other FIELDS codes>], '
        '"uses": [{"field": "<one USES entry>", "reason": "<at most 20 words>"}]}. '
        'Give at most two uses, and give "none" unless a concrete use of this exact statement is plausible.')


def ask(args, model, reasoning, user):
    body = {'model': model, 'temperature': 0, 'max_tokens': args.max_tokens, 'usage': {'include': True},
            'messages': [{'role': 'system', 'content': TASK}, {'role': 'user', 'content': user}]}
    if reasoning:
        body['reasoning'] = json.loads(reasoning)
    for attempt in range(3):
        try:
            req = urllib.request.Request(args.endpoint, data=json.dumps(body).encode(), headers={
                'Authorization': 'Bearer ' + os.environ[args.key_env], 'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=70).read())
            text = (r['choices'][0]['message'].get('content') or '').strip()
            return json.loads(text[text.find('{'): text.rfind('}') + 1]), (r.get('usage') or {}).get('cost') or 0
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit(f'the endpoint refused the request: HTTP {e.code}')
            time.sleep(2 + 2 * attempt)
        except Exception:  # noqa: BLE001  (a failed item is retried on the next run)
            time.sleep(1)
    return None, 0


def merge(answers):
    """answers: {model: reply}. Tags with their level and sources."""
    fields, uses, reasons = {}, {}, {}
    for model, a in answers.items():
        for tag in [a.get('primary')] + list(a.get('secondary') or []):
            if tag:
                fields.setdefault(tag, []).append(model)
        for u in a.get('uses') or []:
            if u.get('field') and u['field'] != 'none':
                uses.setdefault(u['field'], []).append(model)
                reasons.setdefault(u['field'], []).append(u.get('reason', ''))
    level = lambda sources: 1 if len(set(sources)) >= 2 else 2
    return {'field': [{'tag': t, 'level': level(s), 'sources': sorted(set(s))} for t, s in sorted(fields.items())],
            'use': [{'tag': t, 'level': level(s), 'sources': sorted(set(s)), 'reasons': reasons[t]} for t, s in sorted(uses.items())],
            'primary': {m: a.get('primary') for m, a in answers.items()}}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('descriptions'); ap.add_argument('out')
    ap.add_argument('--objects')
    ap.add_argument('--models', nargs=2, default=['anthropic/claude-haiku-5.5', 'openai/gpt-6-luna'])
    ap.add_argument('--reasoning', nargs=2, default=['{"enabled": false}', '{"effort": "minimal"}'])
    ap.add_argument('--endpoint', default='https://openrouter.ai/api/v1/chat/completions')
    ap.add_argument('--key-env', default='OPENROUTER_API_KEY')
    ap.add_argument('--max-tokens', type=int, default=1200)
    ap.add_argument('--seconds', type=float, default=3600)
    ap.add_argument('--workers', type=int, default=24)
    args = ap.parse_args()
    objects = {r['id']: r['object_tags'] for r in map(json.loads, open(args.objects))} if args.objects else {}
    have = {json.loads(line)['id'] for line in open(args.out)} if os.path.exists(args.out) else set()
    todo = [r for r in map(json.loads, open(args.descriptions)) if r['id'] not in have]
    deadline = time.time() + args.seconds

    def one(r):
        if time.time() > deadline:
            return r['id'], None, 0
        user = r['gloss'] + ('\nLibrary notions: ' + ', '.join(objects[r['id']]) if objects.get(r['id']) else '')
        answers, cost = {}, 0
        for model, reasoning in zip(args.models, args.reasoning):
            a, c = ask(args, model, reasoning, user)
            if a is None:
                return r['id'], None, cost
            answers[model] = a; cost += c
        return r['id'], answers, cost

    done = same = 0; spent = 0.0
    with open(args.out, 'a') as out, concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        for uid, answers, cost in pool.map(one, todo):
            spent += cost
            if answers:
                row = merge(answers); row['id'] = uid
                out.write(json.dumps(row, ensure_ascii=False) + '\n')
                done += 1; same += len(set(row['primary'].values())) == 1
    print(f'tagged {done} of {len(todo)} in this run; same primary field from both models: {same}; cost ${spent:.3f}')


if __name__ == '__main__':
    main()
