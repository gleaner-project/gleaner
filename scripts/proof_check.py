"""Check whether a standalone theorem keeps compiling when its own proof is put back.

Pass after compile_check_statements.py. That pass replaces every proof by a placeholder and
drops the definitions of the artifact, so a statement that passes is standalone. This pass
puts the original proof back for the statements marked `ok`. A proof that still compiles
needs nothing from the artifact: the theorem with its proof depends on the base library
alone, and the file that was checked is a file that can be used as it is. Lean decides.

Usage:
    python proof_check.py <src root> <mathlib dir> <work dir> <compile check csv> <out csv>
                          [file list] [files per batch] [json list of [file, line] to restrict to]
                          [json object {"file:line": proof text} of proofs to check instead]

With the last argument the original proofs are not used: each listed statement is compiled
with the given proof, which starts at `:=`. This measures what it takes to prove a statement
again, for comparison with looking it up.

Output columns: file, line, name, proof (`compiles` or `fails`), error (first error message).

With the environment variable GLEANER_AXIOMS=1, `#print axioms` is written after each theorem
and a column `axioms` is added: the axioms Lean reports for the theorem with its proof,
separated by spaces; `none` when it depends on no axiom; `unresolved` when the command could
not name the theorem (for example a protected name) or its answer could not be matched.
"""
import concurrent.futures
import csv
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import compile_check_statements as cc  # noqa: E402

# Lean prints some errors with a code, as in `error(lean.unknownIdentifier): ...`; the code is optional here.
MESSAGE = re.compile(r'^[^\n:]*:(\d+):\d+: (error|warning)(?:\([^)\n]*\))?: (.*)$', re.M)


DECLARED = re.compile(r'(?:theorem|lemma)\s+([^\s:({\[⦃]+)')
AXIOMS = re.compile(r"'(.+?)' (?:depends on axioms: \[([^\]]*)\]|(does not depend on any axioms))", re.S)
PRINT_AXIOMS = os.environ.get('GLEANER_AXIOMS') == '1'


def proof_text(lines, start):
    """The text of a declaration from its top-level `:=` to its last line. `lines` are the
    source lines without comments; `start` is the index of the first line of the statement."""
    end = start + 1
    while end < len(lines) and (not lines[end].strip() or lines[end][:1] in (' ', '\t')):
        end += 1
    block = '\n'.join(lines[start:end]).rstrip()
    cut = cc.top_level_assign(block)
    return block[cut:] if cut >= 0 else None


def main(root, mathlib, work, check, out, file_list='', per_batch=13, only='', given=''):
    root, mathlib, work = pathlib.Path(root), pathlib.Path(mathlib), pathlib.Path(work)
    work.mkdir(parents=True, exist_ok=True)
    restrict = {(f, int(l)) for f, l in json.loads(pathlib.Path(only).read_text())} if only else None
    given = json.loads(pathlib.Path(given).read_text()) if given else None
    ok = {}
    for row in csv.DictReader(open(check)):
        key = (row['file'], int(row['line']))
        if row['status'] == 'ok' and (restrict is None or key in restrict):
            ok.setdefault(row['file'], {})[int(row['line'])] = row['name']
    names = sorted(ok)
    if file_list:
        listed = {line.strip() for line in pathlib.Path(file_list).read_text().splitlines()}
        names = [n for n in names if n in listed]
    parsed = [cc.parse(root / n) for n in names]
    source = [cc.strip_comments((root / n).read_text(errors='ignore').splitlines()) for n in names]
    per_batch = int(per_batch)
    batches = [range(i, min(i + per_batch, len(names))) for i in range(0, len(names), per_batch)]

    def one(kb):
        k, batch = kb
        path = work / f'proof_{k:03d}.lean'
        where = cc.write_batch(path, batch, parsed)
        lines = path.read_text().split('\n')
        new, spans, cursor = [], [], 0
        for f, e, first, last in sorted(where, key=lambda w: w[2]):
            entry = parsed[f][e]
            if entry[0] != 'thm' or entry[2] not in ok[names[f]]:
                continue
            i = last - 1
            while i >= first - 1 and ':= by sorry' not in lines[i]:
                i -= 1
            if given is not None:
                proof = given.get(f'{names[f]}:{entry[2]}')
            else:
                proof = proof_text(source[f], entry[2] - 1)
            if i < first - 1 or i < cursor or proof is None:
                continue
            new += lines[cursor:i]
            begin = len(new) - (i - (first - 1)) + 1
            new += (lines[i].replace(':= by sorry', '') + proof).split('\n')
            last_line, asked = len(new), ''
            if PRINT_AXIOMS:
                declared = DECLARED.search('\n'.join(lines[first - 1:i + 1]))
                if declared:
                    asked = declared.group(1)
                    new.append('#print axioms ' + asked)
            spans.append((begin, last_line, names[f], entry[2], asked))
            cursor = i + 1
        new += lines[cursor:]
        path.write_text('\n'.join(new))
        cc.lean(path, mathlib)
        log = path.with_suffix('.log').read_text()
        errors_at = [(int(l), text) for l, kind, text in MESSAGE.findall(log) if kind == 'error']
        sorry_at = [int(l) for l, kind, text in MESSAGE.findall(log) if 'declaration uses' in text and 'sorry' in text]
        answers = [(m.group(1), 'none' if m.group(3) else ' '.join(sorted(a.strip() for a in m.group(2).replace('\n', ' ').split(',') if a.strip())))
                   for m in AXIOMS.finditer(log)]
        error_lines = {l for l, text in errors_at}
        rows, next_answer = [], 0
        for first, last, name, line, asked in spans:
            errors = [text for l, text in errors_at if first <= l <= last]
            uses_sorry = any(first <= l <= last for l in sorry_at)
            good = not errors and not uses_sorry
            # An unknown name says most about the cause, so it is reported before other errors.
            unknown = [text for text in errors if 'nknown' in text]
            row = (name, line, ok[name][line], 'compiles' if good else 'fails',
                   '' if good else ((' | '.join(errors[:3])[:900] if given is not None else (unknown or errors)[0][:200])
                                    if errors else 'the proof itself contains sorry'))
            if PRINT_AXIOMS:
                axioms = 'unresolved'
                if asked and (last + 1) not in error_lines and next_answer < len(answers):
                    full, listed = answers[next_answer]
                    next_answer += 1
                    short = asked.replace('_root_.', '').replace('«', '').replace('»', '')
                    axioms = listed if full.replace('«', '').replace('»', '').endswith(short) else 'unresolved'
                row += (axioms,)
            rows.append(row)
        print(f'batch {k} done', flush=True)
        return rows

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        rows = sorted(r for part in pool.map(one, enumerate(batches)) for r in part)
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['file', 'line', 'name', 'proof', 'error'] + (['axioms'] if PRINT_AXIOMS else []))
        w.writerows(rows)


if __name__ == '__main__':
    main(*sys.argv[1:10])
