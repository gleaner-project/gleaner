"""Find the facts that a Lean project assumes without proof, and look each one up in the catalogue. No model, no GPU.

A Lean project can declare an `axiom`, a statement that is accepted without proof. People do this for a known result that
Mathlib does not have yet. This script lists the axioms of a project and searches the catalogue of the Riemann Hypothesis
proof for each of them, because the proof may hold the missing result as a theorem.

Usage:
    python scripts/gleaner_axioms.py <folder of the Lean project, or one .lean file> [-k 5]

It needs only the Python standard library and prints JSON: for each axiom its name, place, Lean statement and documentation,
the words that were searched, and the cards that match best. The project is read and not changed. `examples/close-an-axiom/`
shows the whole way, from the search to a project that builds without the axiom.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gleaner_query import Catalogue  # noqa: E402

AXIOM = re.compile(r'(?m)^[ \t]*(?:@\[[^\]\n]*\][ \t\n]*)*(?:(?:private|protected|noncomputable|unsafe|public|scoped)[ \t]+)*axiom[ \t\n]+([^\s:({\[⦃]+)')
NEXT = re.compile(r'\n(?=[ \t]*(?:@\[|#|end\b|section\b|(?:theorem|lemma|def|abbrev|axiom|instance|structure|class|inductive|opaque|example|namespace|open|variable|'
                  r'noncomputable|private|protected|public|unsafe|set_option|attribute|notation|macro|syntax|local|scoped) ))')
NO_CONTENT = set('axiom axioms axiomatized axiomatised theorem lemma classical known result standard textbook mathlib lean ax stated statement note '
                 'verified absent assumed assumption proof proved'.split())
VALUE = re.compile(r':\s*(?:ℝ|ℂ|ℕ|ℤ|ℚ|Prop|Type\S*|Sort\S*)(?:\s*→\s*(?:ℝ|ℂ|ℕ|ℤ|ℚ|Prop|Type\S*))*$')
STEPS = ['Compare the description of each card with the axiom. If none fits, search again in your own words: '
         'python scripts/gleaner_query.py search "<the fact in one sentence>"',
         'Read the Lean statement of a card that fits: python scripts/gleaner_query.py statement <id>',
         'Take the theorem out with its proof: python scripts/gleaner_take.py (see examples/close-an-axiom/README.md)',
         'Replace the axiom by a theorem with the same statement, build the project, and compare #print axioms before and after.']


def without_comments(text):
    """The text with every comment blanked, line breaks kept. Block comments of Lean can be nested."""
    out, i, depth = [], 0, 0
    while i < len(text):
        two = text[i:i + 2]
        if two == '/-' or (depth and two == '-/'):
            depth += 1 if two == '/-' else -1
            out.append('  ')
            i += 2
        elif depth:
            out.append('\n' if text[i] == '\n' else ' ')
            i += 1
        elif two == '--':
            j = text.find('\n', i)
            j = len(text) if j < 0 else j
            out.append(' ' * (j - i))
            i = j
        else:
            out.append(text[i])
            i += 1
    return ''.join(out)


def documentation(text, start):
    """The documentation comment that stands directly before a declaration."""
    end = text.rfind('-/', 0, start)
    if end < 0 or re.sub(r'@\[[^\]]*\]|open [^\n]* in|\b(?:private|protected|noncomputable|public)\b', '', text[end + 2:start]).strip():
        return ''
    begin = text.rfind('/--', 0, end)
    return ' '.join(text[begin + 3:end].split()) if begin >= 0 else ''


def searches(name, doc):
    """What to search for: each of the first sentences of the documentation, and the words of the name. A documentation says
    the fact in one sentence and its history in the others, so each sentence is searched by itself."""
    doc = re.sub(r'\([^()]*(?:\d{4}|[Tt]hm|[Tt]heorem \d|§)[^()]*\)|`[^`]*`|\$[^$]*\$|[*_]', ' ', doc)
    out = []
    for s in re.split(r'(?<=[.:])\s+', doc)[:4] + [re.sub(r'(?<=[a-z])(?=[A-Z])|[._]', ' ', name)]:
        words = [w for w in re.findall(r"[^\W\d_][\w'’-]*", s) if w.lower() not in NO_CONTENT]
        if len([w for w in words if len(w) > 2]) >= 2:
            out.append(' '.join(words))
    return out


def axioms(path):
    """Every axiom that the Lean files under a folder declare, outside the build folder."""
    files = [path] if os.path.isfile(path) else sorted(
        os.path.join(d, f) for d, dirs, names in os.walk(path) if not dirs.__setitem__(slice(None), [x for x in dirs if x not in ('.lake', '.git', 'build')])
        for f in names if f.endswith('.lean'))
    found = []
    for file in files:
        text = open(file, encoding='utf-8', errors='replace').read()
        if 'axiom' not in text:
            continue
        code = without_comments(text)
        for m in AXIOM.finditer(code):
            stop = NEXT.search(code, m.end())
            doc = documentation(text, m.start())
            found.append({'name': m.group(1), 'file': os.path.relpath(file, path) if os.path.isdir(path) else os.path.basename(file),
                          'line': code.count('\n', 0, code.index('axiom', m.start())) + 1,
                          'statement': ' '.join(code[m.start():stop.start() if stop else None].split()), 'documentation': doc})
    return len(files), found


def look_up(path, k=5, catalogue=None):
    """The axioms of a project, each with the cards of the catalogue that match it best."""
    catalogue = catalogue or Catalogue()
    n, found = axioms(path)
    by_id = {c['id']: c for c in catalogue.cards}
    for a in found:
        if VALUE.search(a['statement']):        # a constant or a predicate without a definition: no fact to look up
            a['kind'], a['searched'], a['cards'] = 'a value, not a fact', [], []
            continue
        a['kind'], a['searched'] = 'a fact', searches(a['name'], a['documentation'])
        rank = {}
        for q in a['searched']:                 # a card that several searches rank high comes first
            for i, c in enumerate(catalogue.search(q, k=20)):
                rank[c['id']] = rank.get(c['id'], 0) + 1 / (10 + i)
        best = sorted(rank, key=lambda c: -rank[c])[:k]
        a['cards'] = [{key: by_id[c].get(key) for key in ('id', 'name', 'gloss', 'link')} for c in best]
    return {'lean_files_read': n, 'axioms': found, 'next_steps': STEPS if found else ['The project declares no axiom.']}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('project')
    ap.add_argument('-k', type=int, default=5)
    a = ap.parse_args()
    if not os.path.exists(a.project):
        sys.exit(f'{a.project} does not exist')
    print(json.dumps(look_up(a.project, a.k), indent=1, ensure_ascii=False))
