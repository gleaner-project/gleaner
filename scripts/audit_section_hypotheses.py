"""Audit: which cards sit under an `include` of a section hypothesis. No model is called.

In Lean 4 a section can declare a hypothesis with `variable (h : P x)` and add it to every later theorem with
`include h`. The hypothesis is then part of the theorem although the line with the statement does not show it.
For a card this matters in two ways:

    hidden hypothesis    the statement on the theorem's own lines is not the whole statement;
    tied to the proof    the included hypothesis is stated with a definition of the proof, so the theorem is
                         not standalone, although its own lines elaborate against the base library alone.

The script reads the sources once (a .tar.gz of the repository, streamed from a URL or a local file), follows
namespaces, sections, `variable`, `include` and `omit`, and reports for every card the included section
hypotheses in force. A hypothesis counts as tied to the proof when its type names a definition that the
project declares: in the same file, in an enclosing or opened namespace, by its full name, or through another
variable that is tied.

Usage:
    python scripts/audit_section_hypotheses.py <tar.gz file or URL> <cards.jsonl.gz> <out dir> [--src-prefix src/]
"""
import argparse
import collections
import csv
import gzip
import io
import json
import os
import re
import tarfile
import urllib.request

MOD = r'(?:@\[[^\]]*\]\s*)*(?:(?:public|private|protected|noncomputable|scoped|local|unsafe|partial|nonrec|meta)\s+)*'
THM = re.compile(r'^\s*' + MOD + r'(theorem|lemma)\s+([^\s:({\[⦃]+)')
DEF = re.compile(r'^\s*' + MOD + r'(def|structure|class|abbrev|inductive|opaque|class inductive)\s+([^\s:({\[⦃]+)')
IDENT = re.compile(r"[A-Za-z_Ͱ-Ͽ℀-⅏][A-Za-z0-9_'!?Ͱ-Ͽ₀-ₜ℀-⅏]*(?:\.[A-Za-z_Ͱ-Ͽ][A-Za-z0-9_'!?Ͱ-Ͽ₀-ₜ]*)*")
PREFIX = re.compile(r'^\s*(include|omit|open|set_option)\b(.*)\bin\s*$')


def binders(text):
    """(names, type) for every bracket group of a `variable` command that has a colon."""
    out, depth, start = [], 0, None
    pairs = {'(': ')', '{': '}', '[': ']', '⦃': '⦄'}
    closing = set(pairs.values())
    for i, ch in enumerate(text):
        if ch in pairs:
            if depth == 0:
                start = i
            depth += 1
        elif ch in closing and depth:
            depth -= 1
            if depth == 0:
                inner = text[start + 1:i]
                if ':' in inner:
                    names, typ = inner.split(':', 1)
                    out.append((names.split(), typ.strip()))
    return out


def scan(path, text, card_lines):
    """Per card line: the included hypotheses in force, as (name, type). Also the definitions the file declares."""
    frames = [{'ns': '', 'vars': {}, 'inc': [], 'omit': set(), 'open': [], 'raw': []}]
    declared, found = [], {}
    lines = text.split('\n')
    pend_inc, pend_omit, prefix_start, i, n = [], set(), None, 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s or s.startswith('--'):
            i += 1
            continue
        m = PREFIX.match(ln)
        if m:
            if prefix_start is None:
                prefix_start = i
            names = m.group(2).split()
            if m.group(1) == 'include':
                pend_inc += names
            elif m.group(1) == 'omit':
                pend_omit |= set(names)
            i += 1
            continue
        if s.startswith('@[') and not THM.match(ln) and not DEF.match(ln):
            if prefix_start is None:
                prefix_start = i
            i += 1
            continue
        word = s.split()[0]
        t = THM.match(ln)
        if t:
            first = prefix_start if prefix_start is not None else i
            hit = [L for L in card_lines if first + 1 <= L <= i + 1]
            if hit:
                variables, inc, om = {}, [], set(pend_omit)
                for f in frames:
                    variables.update(f['vars'])
                    inc += f['inc']
                    om |= f['omit']
                names = [x for x in dict.fromkeys(inc + pend_inc) if x not in om]
                ns = [f['ns'] for f in frames if f['ns']]
                opens = [o for f in frames for o in f['open']]
                for L in hit:
                    found[L] = ([(x, variables.get(x, '')) for x in names], dict(variables), ns, opens, [b for f in frames for b in f['raw']])
        elif DEF.match(ln):
            name = DEF.match(ln).group(2)
            prefix = '.'.join(f['ns'] for f in frames if f['ns'])
            declared.append(name if name.startswith('_root_.') else (prefix + '.' + name if prefix else name))
        elif word == 'namespace':
            frames.append({'ns': s.split()[1] if len(s.split()) > 1 else '', 'vars': {}, 'inc': [], 'omit': set(), 'open': [], 'raw': []})
        elif word == 'section' or s.startswith('noncomputable section') or s.startswith('public section'):
            frames.append({'ns': '', 'vars': {}, 'inc': [], 'omit': set(), 'open': [], 'raw': []})
        elif word == 'end' and len(frames) > 1:
            frames.pop()
        elif word == 'open':
            frames[-1]['open'] += [x for x in s.split()[1:] if x not in ('in', 'scoped', 'hiding', 'renaming')]
        elif word == 'variable':
            # a `variable` command runs over the following indented lines
            block = s
            while i + 1 < n:
                nxt = lines[i + 1]
                open_ = block.count('(') + block.count('{') + block.count('[') + block.count('⦃') > block.count(')') + block.count('}') + block.count(']') + block.count('⦄')
                if not (open_ or (nxt.strip() and nxt[0] in ' \t')):
                    break
                i += 1
                if not nxt.strip().startswith('--'):
                    block += ' ' + nxt.strip()
            frames[-1]['raw'].append(block)
            for names, typ in binders(block[len('variable'):]):
                for x in names:
                    frames[-1]['vars'][x] = typ
        elif word == 'include':
            frames[-1]['inc'] += s.split()[1:]
        elif word == 'omit':
            frames[-1]['omit'] |= set(s.split()[1:])
        pend_inc, pend_omit, prefix_start = [], set(), None
        i += 1
    return found, declared


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('source')
    ap.add_argument('cards')
    ap.add_argument('out')
    ap.add_argument('--src-prefix', default='src/')
    args = ap.parse_args()
    cards = collections.defaultdict(dict)
    with gzip.open(args.cards, 'rt') as fh:
        for raw in fh:
            c = json.loads(raw)
            cards[c['file']][int(c['line_start'])] = c
    stream = urllib.request.urlopen(args.source, timeout=120) if args.source.startswith('http') else open(args.source, 'rb')
    per_card, own_full, own_by_file, files = {}, set(), {}, 0
    with tarfile.open(fileobj=stream, mode='r|gz') as tar:
        for member in tar:
            if not member.isfile() or not member.name.endswith('.lean'):
                continue
            rel = member.name.split('/', 1)[1]
            if not rel.startswith(args.src_prefix):
                continue
            rel = rel[len(args.src_prefix):]
            text = tar.extractfile(member).read().decode('utf-8', 'replace')
            found, declared = scan(rel, text, sorted(cards.get(rel, {})))
            files += 1
            if files % 10000 == 0:
                print(files, 'files read', flush=True)
            own_full.update(d.replace('_root_.', '') for d in declared)
            if rel in cards:
                own_by_file[rel] = {d.split('.')[-1] for d in declared}
                for line, rec in found.items():
                    per_card[(rel, line)] = rec
    suffix = collections.defaultdict(set)
    for name in own_full:
        suffix[name.split('.')[-1]].add(name)

    def names_own(typ, rel, ns, opens):
        for tok in IDENT.findall(typ):
            last = tok.split('.')[-1]
            if '.' not in tok:
                if tok in own_by_file.get(rel, ()):
                    return tok
                scopes = ['.'.join(ns[:k]) for k in range(len(ns), 0, -1)] + opens
                if any((sc + '.' + tok) in own_full for sc in scopes):
                    return tok
            elif tok in own_full or any(full.endswith('.' + tok) for full in suffix.get(last, ())):
                return tok
        return ''

    rows, count = [], collections.Counter()
    for rel, by_line in cards.items():
        for line, c in by_line.items():
            count['cards'] += 1
            rec = per_card.get((rel, line))
            if rec is None:
                count['cards_not_located'] += 1
                continue
            included, variables, ns, opens = rec[:4]
            if not included:
                continue
            count['cards_with_included_hypothesis'] += 1
            tied_vars = {x for x, typ in variables.items() if names_own(typ, rel, ns, opens)}
            for _ in range(3):  # a variable whose type uses a tied variable is tied
                tied_vars |= {x for x, typ in variables.items() if tied_vars & set(IDENT.findall(typ))}
            tied = [x for x, _ in included if x in tied_vars]
            count['cards_with_hypothesis_tied_to_the_proof'] += bool(tied)
            count['cards_with_a_hypothesis_whose_declaration_was_not_found'] += any(not typ for _, typ in included)
            count['tagged_cards_with_included_hypothesis'] += bool(c.get('use'))
            rows.append({'id': c['id'], 'name': c['name'], 'included': ' '.join(x for x, _ in included),
                         'tied_to_the_proof': ' '.join(tied), 'has_use_tag': int(bool(c.get('use')))})
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, 'section_hypotheses.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['id', 'name', 'included', 'tied_to_the_proof', 'has_use_tag'])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r['id']))
    summary = {'source_files_read': files, 'definitions_declared_by_the_project': len(own_full), **count}
    json.dump(summary, open(os.path.join(args.out, 'section_hypotheses_summary.json'), 'w'), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == '__main__':
    main()
