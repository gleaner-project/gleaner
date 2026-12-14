"""Search a card file by words, with nothing but Python (step 5, index: the search that needs no GPU).

Ranks cards by BM25 over the name, the gloss and the object tags of each card. Names and tags
are split into their words, so `Matrix.conjTranspose` matches "conj transpose matrix".

Usage:
    python search_cards.py <cards.jsonl or cards.jsonl.gz> "<query>" [-k 10] [--area FOLDER] [--json]

As a module:  index = Index(path); index.search("query", k=10)
"""
import argparse
import collections
import gzip
import json
import math
import re

STOP = set('the a an of and or to in is are be for on with by that this then if let it as at from all any every each '
           'there such has have its which also both we can not no over under into'.split())


def words(text):
    text = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', text)
    out = []
    for t in re.findall(r'[A-Za-z]+', text):
        t = t.lower()
        if len(t) < 2 or t in STOP:
            continue
        if len(t) > 3 and t.endswith('s') and not t.endswith('ss'):
            t = t[:-1]
        out.append(t)
    return out


class Index:
    def __init__(self, path):
        opener = gzip.open if str(path).endswith('.gz') else open
        with opener(path, 'rt') as fh:
            self.cards = [json.loads(line) for line in fh if line.strip()]
        self.postings = collections.defaultdict(list)   # word -> [(card, count)]
        self.length = []
        for i, c in enumerate(self.cards):
            text = ' '.join([c.get('name', ''), c.get('gloss', ''), ' '.join(c.get('object_tags', []))])
            counts = collections.Counter(words(text))
            self.length.append(sum(counts.values()))
            for w, n in counts.items():
                self.postings[w].append((i, n))
        self.average = sum(self.length) / max(1, len(self.length))

    def search(self, query, k=10, area=None):
        n = len(self.cards)
        score = collections.defaultdict(float)
        for w in set(words(query)):
            hits = self.postings.get(w)
            if not hits:
                continue
            idf = math.log(1 + (n - len(hits) + 0.5) / (len(hits) + 0.5))
            for i, f in hits:
                score[i] += idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * self.length[i] / self.average))
        ranked = sorted(score, key=lambda i: -score[i])
        if area:
            ranked = [i for i in ranked if area in self.cards[i].get('library_area', [])]
        return [(round(score[i], 2), self.cards[i]) for i in ranked[:k]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cards'); ap.add_argument('query')
    ap.add_argument('-k', type=int, default=10); ap.add_argument('--area'); ap.add_argument('--json', action='store_true')
    args = ap.parse_args()
    for s, c in Index(args.cards).search(args.query, args.k, args.area):
        if args.json:
            print(json.dumps(c, ensure_ascii=False))
        else:
            print(f"{s:7.2f}  {c['name']}\n         {c.get('gloss', '')}\n         {c.get('link', c['file'] + ':' + str(c['line_start']))}")


if __name__ == '__main__':
    main()
