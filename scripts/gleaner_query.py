"""Look things up in the Gleaner results from the command line or from Python. No model, no GPU.

Usage (from the repository root):
    python scripts/gleaner_query.py search "determinant bounded by the product of the row norms" [-k 10] [--area FOLDER]
    python scripts/gleaner_query.py card det_norm_le_prod_rows          (a Lean name or a card id)
    python scripts/gleaner_query.py fields                               (the applied fields)
    python scripts/gleaner_query.py field cryptography [--need L3]       (needs of a field and the theorems that answer them)
    python scripts/gleaner_query.py fact standalone                      (a fact id, or words; without an argument, all ids)
    python scripts/gleaner_query.py tags object                          (the tag vocabulary with counts: object or area)
    python scripts/gleaner_query.py published "local Langlands"          (named statements of published results; without words, the counts)
    python scripts/gleaner_query.py mainline [--level 4]                 (the first levels of the main line, with descriptions)

`search` looks in two places: the cards, and the needs of the applied fields. A query in the words of a field
often matches a need, and the need lists the theorems that answer it.

Every command prints JSON. As a module:  cat = Catalogue(); cat.search("..."); cat.card("..."); cat.field("cryptography")
The MCP server in gleaner_mcp.py offers the same operations to an agent.
"""
import argparse
import collections
import csv
import glob
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import search_cards  # noqa: E402

CARDS_DIR = os.path.join('results', 'riemann-hypothesis-alpoge-0ca81d6')
FIRST_DIR = os.path.join('results', 'riemann-hypothesis-first-release')
ORDER = {'direct': 0, 'special_case': 1, 'tool': 2, 'background': 3}


def brief(card, full=False):
    """The fields of a card an answer usually needs; the whole card with full=True."""
    if full:
        return card
    out = {k: card[k] for k in ('id', 'name', 'kind', 'gloss', 'link', 'statement_carry') if k in card}
    for k in ('overlap', 'closed_by', 'library_area', 'object_tags'):
        if card.get(k):
            out[k] = card[k]
    if card.get('use'):
        out['use'] = [{'field': u['field'], 'need': u['need'], 'level': u['level'],
                       'answers': sorted(set(u['sources'].values()), key=lambda a: ORDER.get(a, 9))} for u in card['use']]
    return out


class Catalogue:
    def __init__(self, root=ROOT):
        self.root = root
        self._index = self._facts = self._profiles = self._by_need = self._need_index = None

    @property
    def index(self):
        if self._index is None:
            self._index = search_cards.Index(os.path.join(self.root, CARDS_DIR, 'cards.jsonl.gz'))
        return self._index

    @property
    def cards(self):
        return self.index.cards

    def search(self, query, k=10, area=None, full=False):
        """Cards ranked by word match (BM25) over name, description and object tags."""
        return [dict(brief(c, full), score=s) for s, c in self.index.search(query, k=k, area=area)]

    def card(self, key, full=True):
        """Cards with this id, this Lean name, or a Lean name that ends with this (at most 5)."""
        hits = [c for c in self.cards if c['id'] == key or c['name'] == key]
        if not hits:
            hits = [c for c in self.cards if c['name'].endswith('.' + key)]
        return [brief(c, full) for c in hits[:5]]

    @property
    def profiles(self):
        if self._profiles is None:
            self._profiles = {}
            for path in sorted(glob.glob(os.path.join(self.root, CARDS_DIR, 'fields', '*_profile.json'))):
                p = json.load(open(path, encoding='utf-8'))
                self._profiles[p['field']] = p
            self._by_need = {}
            for c in self.cards:
                for u in c.get('use') or []:
                    self._by_need.setdefault((u['field'], u['need']), []).append((c, u))
        return self._profiles

    def fields(self):
        """The applied fields: identifier, name, number of needs, needs with a statement-level answer."""
        out = []
        for f, p in self.profiles.items():
            level = sum(1 for n in p['needs'] if self._answers(f, n['id'], statement_level=True))
            out.append({'field': f, 'name': p['name'], 'needs': len(p['needs']), 'needs_with_statement_level_answer': level})
        return out

    def _answers(self, field, need, statement_level=False, limit=None):
        rows = []
        for c, u in self._by_need.get((field, need), []):
            answers = set(u['sources'].values())
            worst = max(ORDER.get(a, 9) for a in answers)
            if statement_level and not (u['level'] == 1 and worst <= 1):
                continue
            rows.append((u['level'], worst, c['name'], c, u))
        rows.sort(key=lambda r: r[:3])
        return [{'name': c['name'], 'id': c['id'], 'level': u['level'], 'answers': u['sources'], 'reason': u.get('reason', ''),
                 'gloss': c.get('gloss', ''), 'link': c.get('link', '')} for _, _, _, c, u in rows[:limit]]

    def field(self, field, need=None, per_need=3):
        """Needs of a field with the theorems that answer them. Level 1: both judging models gave an answer.
        Answers: direct (the full statement), special_case, tool (a lemma used to prove or apply the fact), background."""
        p = self.profiles.get(field)
        if p is None:
            return {'error': 'unknown field', 'fields': sorted(self.profiles)}
        needs = [n for n in p['needs'] if need in (None, n['id'])]
        return {'field': field, 'name': p['name'], 'profile_version': p.get('version'),
                'needs': [{'id': n['id'], 'area': n.get('area'), 'need': n['need'],
                           'theorems': self._answers(field, n['id'], limit=None if need else per_need)} for n in needs]}

    def needs(self, query, k=3, per_need=3):
        """Needs of the field profiles ranked by word match with the query, each with its best answer
        (direct, special_case, tool or none) and the theorems that answer it."""
        self.profiles
        if self._need_index is None:
            docs = [(f, n) for f, p in self._profiles.items() for n in p['needs']]
            counts = [collections.Counter(search_cards.words(n['need'])) for _, n in docs]
            df = collections.Counter(w for c in counts for w in c)
            self._need_index = (docs, counts, df, sum(sum(c.values()) for c in counts) / max(1, len(docs)))
        docs, counts, df, average = self._need_index
        want, scores = set(search_cards.words(query)), []
        for i, c in enumerate(counts):
            length = sum(c.values())
            s = sum(math.log(1 + (len(docs) - df[w] + 0.5) / (df[w] + 0.5)) * c[w] * 2.2 / (c[w] + 1.2 * (0.25 + 0.75 * length / average))
                    for w in want if w in c)
            if s > 0:
                scores.append((s, i))
        out = []
        for s, i in sorted(scores, reverse=True)[:k]:
            f, n = docs[i]
            best = self.best_answers.get((f, n['id']))
            if best is None:
                level1 = [max(ORDER.get(a, 9) for a in u['sources'].values()) for _, u in self._by_need.get((f, n['id']), []) if u['level'] == 1]
                best = {0: 'direct', 1: 'special_case', 2: 'tool'}.get(min(level1, default=9), 'none')
            out.append({'field': f, 'need': n['id'], 'text': n['need'], 'score': round(s, 2), 'best_answer': best,
                        'theorems': self._answers(f, n['id'], limit=per_need)})
        return out

    @property
    def best_answers(self):
        """Best answer per need from tags/field_needs.csv, which applies the audit and the reviewed answers."""
        if getattr(self, '_best', None) is None:
            path = os.path.join(self.root, CARDS_DIR, 'tags', 'field_needs.csv')
            self._best = {}
            if os.path.exists(path):
                with open(path, encoding='utf-8') as fh:
                    self._best = {(r['field'], r['need']): r['best_answer'] for r in csv.DictReader(fh)}
        return self._best

    def published(self, query=None, k=10):
        """Named statements of published results in the first release. With words: the statements ranked by word
        match over title, description, authors and Lean name. Without: the counts."""
        base = os.path.join(self.root, FIRST_DIR, 'published')
        if not query:
            return json.load(open(os.path.join(base, 'summary.json'), encoding='utf-8'))
        rows = json.load(open(os.path.join(base, 'statements_described.json'), encoding='utf-8'))['statements']
        counts = [collections.Counter(search_cards.words(' '.join([r.get('title', ''), r.get('description', ''), r.get('named_after', ''),
                                                                      r.get('area', ''), re.sub(r'(?<=[a-z])(?=[A-Z])|[._]', ' ', r['name'].split('Published.')[-1])])))
                  for r in rows]
        df = collections.Counter(w for c in counts for w in c)
        average = sum(sum(c.values()) for c in counts) / max(1, len(rows))
        want, scores = set(search_cards.words(query)), []
        for i, c in enumerate(counts):
            length = sum(c.values())
            sc = sum(math.log(1 + (len(rows) - df[w] + 0.5) / (df[w] + 0.5)) * c[w] * 2.2 / (c[w] + 1.2 * (0.25 + 0.75 * length / average))
                     for w in want if w in c)
            if sc > 0:
                scores.append((sc, i))
        keep = ('name', 'title', 'description', 'named_after', 'area', 'stated_as', 'theorem', 'used_by_main', 'statement_carry', 'module', 'start_line')
        return [{**{key: rows[i].get(key, '') for key in keep}, 'score': round(sc, 2)} for sc, i in sorted(scores, reverse=True)[:k]]

    def main_line(self, level=None):
        """The theorems on the first levels of the main line with their titles and descriptions (written by a model)."""
        base = os.path.join(self.root, FIRST_DIR)
        line = json.load(open(os.path.join(base, 'main_line.json'), encoding='utf-8'))
        path = os.path.join(base, 'main_line_descriptions.json')
        text = {t['name']: t for t in json.load(open(path, encoding='utf-8'))['theorems']} if os.path.exists(path) else {}
        first = [{**t, 'title': text.get(t['name'], {}).get('title', ''), 'description': text.get(t['name'], {}).get('description', '')}
                 for t in line['first_levels'] if level is None or t['level'] == level]
        return {'main_theorem': line['main_theorem'], 'levels': line['levels'], 'theorems_on_the_main_line': line['theorems_on_the_main_line'],
                'theorems_per_level': line['theorems_per_level'], 'first_levels': first}

    def find(self, query, k=10, area=None, full=False):
        """Search both ways: cards by word match, and the needs of applied fields that match the words.
        `match` says how much of the query the best card covers, so that a reader can tell a hit from noise."""
        cards = self.search(query, k, area, full)
        want = sorted(set(search_cards.words(query)))
        absent = [w for w in want if w not in self.index.postings]
        covered = 0.0
        if cards and want:
            top = next(c for c in self.cards if c['id'] == cards[0]['id'])
            have = set(search_cards.words(' '.join([top.get('name', ''), top.get('gloss', ''), ' '.join(top.get('object_tags', []))])))
            covered = sum(1 for w in want if w in have) / len(want)
        if not want:
            note = 'The query has no word the search can use. The search matches English words of the descriptions and Lean names.'
        elif not cards:
            note = 'No card matches any word of the query.'
        elif absent or covered < 0.6:
            note = ('No card matches the query well' + (': no card contains ' + ', '.join(repr(w) for w in absent) if absent else '') +
                    f'. The best card covers {round(100 * covered)}% of the words of the query, so the cards below are probably not what you '
                    'are looking for. The catalogue may not hold this fact; try the words a mathematician would use for it, or look at needs_of_fields.')
        else:
            note = ''
        return {'match': {'words_of_the_query': want, 'words_in_no_card': absent, 'share_covered_by_the_best_card': round(covered, 2),
                          'good_match': bool(cards) and not absent and covered >= 0.6, 'note': note},
                'cards': cards, 'needs_of_fields': self.needs(query)}

    def statement(self, key, lines=40):
        """The Lean statement of a card, fetched from the source repository to this machine (the catalogue holds no
        source text). Returns the lines from the start of the theorem to the end of its statement."""
        import urllib.request
        out = []
        for c in [c for c in self.cards if c['id'] == key or c['name'] == key or c['name'].endswith('.' + key)][:3]:
            raw = c['link'].split('#')[0].replace('https://github.com/', 'https://raw.githubusercontent.com/').replace('/blob/', '/')
            try:
                with urllib.request.urlopen(raw, timeout=60) as fh:
                    text = fh.read().decode('utf-8', 'ignore').splitlines()
            except Exception as e:  # noqa: BLE001
                out.append({'id': c['id'], 'name': c['name'], 'error': f'could not fetch {raw}: {type(e).__name__}'})
                continue
            i, got = c['line_start'] - 1, []
            while i < len(text) and len(got) < lines:
                got.append(text[i]); i += 1
                if ':=' in got[-1]:
                    break
            out.append({'id': c['id'], 'name': c['name'], 'source': raw, 'line': c['line_start'], 'statement': '\n'.join(got),
                        'description': c.get('gloss', ''), 'note': 'Fetched from the source repository; the proof was published without a licence.'})
        return out or {'error': 'no card with this id or name'}

    def tags(self, kind='object', k=50):
        """The tag vocabulary with the number of cards per tag: kind is object or area."""
        name = 'object_tags.csv' if kind.startswith('object') else 'library_areas.csv'
        with open(os.path.join(self.root, CARDS_DIR, 'tags', name), encoding='utf-8') as fh:
            rows = list(csv.reader(fh))
        return {'kind': rows[0][0], 'distinct': len(rows) - 1, 'most_used': [{'tag': r[0], 'cards': int(r[1])} for r in rows[1:k + 1]]}

    @property
    def facts(self):
        if self._facts is None:
            self._facts = json.load(open(os.path.join(self.root, 'results', 'facts.json'), encoding='utf-8'))['facts']
        return self._facts

    def fact(self, key=None, k=8):
        """A fact by id; otherwise the facts whose id or definition match the words; without a key, all ids."""
        if not key:
            return [f['id'] for f in self.facts]
        exact = [f for f in self.facts if f['id'] == key]
        if exact:
            return exact
        want = set(re.findall(r'[a-z0-9]+', key.lower()))
        scored = []
        for f in self.facts:
            have = set(re.findall(r'[a-z0-9]+', (f['id'] + ' ' + f['definition']).lower()))
            n = len(want & have)
            if n:
                scored.append((-n, len(have), f['id'], f))
        return [f for *_, f in sorted(scored, key=lambda r: r[:3])[:k]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='command', required=True)
    s = sub.add_parser('search'); s.add_argument('query'); s.add_argument('-k', type=int, default=10)
    s.add_argument('--area'); s.add_argument('--full', action='store_true')
    c = sub.add_parser('card'); c.add_argument('key')
    st = sub.add_parser('statement'); st.add_argument('key')
    sub.add_parser('fields')
    f = sub.add_parser('field'); f.add_argument('field'); f.add_argument('--need')
    t = sub.add_parser('fact'); t.add_argument('key', nargs='*')
    g = sub.add_parser('tags'); g.add_argument('kind', nargs='?', default='object', choices=['object', 'area']); g.add_argument('-k', type=int, default=50)
    pb = sub.add_parser('published'); pb.add_argument('query', nargs='?'); pb.add_argument('-k', type=int, default=10)
    ml = sub.add_parser('mainline'); ml.add_argument('--level', type=int)
    args = ap.parse_args()
    cat = Catalogue()
    if args.command == 'search':
        out = cat.find(args.query, args.k, args.area, args.full)
    elif args.command == 'card':
        out = cat.card(args.key)
    elif args.command == 'statement':
        out = cat.statement(args.key)
    elif args.command == 'fields':
        out = cat.fields()
    elif args.command == 'field':
        out = cat.field(args.field, args.need)
    elif args.command == 'tags':
        out = cat.tags(args.kind, args.k)
    elif args.command == 'published':
        out = cat.published(args.query, args.k)
    elif args.command == 'mainline':
        out = cat.main_line(args.level)
    else:
        out = cat.fact(' '.join(args.key))
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
