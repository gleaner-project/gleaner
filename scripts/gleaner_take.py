"""Take theorems of the catalogue out of the proof as a Lean file that needs the base library alone.

    python scripts/gleaner_take.py <src root> <file> <line>[,<line>...] [--out FILE] [--mathlib DIR]
    python scripts/gleaner_take.py https://raw.githubusercontent.com/<owner>/<repository>/<commit>/src <file> <line> ...
    python scripts/gleaner_take.py <src root> --cards cards.jsonl.gz --out-dir DIR [--mathlib DIR]

<src root> is the `src` folder of your own copy of the proof at the commit the cards were made from
(see version.json). The catalogue does not contain the source of the proof; this script reads it from
your copy. <file> and <line> are the fields `file` and `line_start` of a card.

The first form writes one Lean file: `import Mathlib`, the namespaces, sections, `open` and `variable`
commands of the source file, and the chosen theorems with their own proofs and their own names. Use it
for cards whose `proof_standalone` is true: for those the result compiles as it is.

The second form writes one such file for every source file that holds a card with `proof_standalone`
true, with all those theorems of the file, under DIR with the folder structure of the proof. Each file
imports the base library alone, so any of them can be copied into a project that uses the same commit
of the base library (version.json). No model is used.

The source root can be an address instead of a folder: the script then fetches that one file and you do
not need a copy of the whole proof (the copy is kept in ~/.cache/gleaner).

The commands of the source file can mention things of the proof that the theorem does not need: an `open`
of a namespace of the proof, a `variable` of a type the proof defines. Namespaces that are opened are
declared first, so that `open` does not fail. With --mathlib DIR (a built copy of the base library at that
commit) the file is also compiled, the commands of the context that fail are removed, and the script says
whether the result compiles; it exits with status 1 when it does not.
"""
import argparse, gzip, json, os, pathlib, re, subprocess, sys, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import compile_check_statements as cc  # noqa: E402
import proof_check  # noqa: E402


OPENED = re.compile(r'^\s*open\s+(?:scoped\s+)?([^()\n]*?)(?:\s+(?:in|hiding|renaming)\b.*|\s*\(.*)?$', re.M)
ERROR = re.compile(r'(?m)^[^\n:]*:(\d+):\d+: error')


def local_root(root, file):
    """A folder that holds `file`: `root` itself, or a cache into which the file is fetched when `root` is an address."""
    if not re.match(r'^https?://', str(root)):
        return root
    cache = pathlib.Path(os.path.expanduser('~/.cache/gleaner')) / re.sub(r'[^A-Za-z0-9._-]+', '_', str(root))
    target = cache / file
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(str(root).rstrip('/') + '/' + file, timeout=60) as fh:
            target.write_bytes(fh.read())
    return cache


def take(root, file, lines):
    """The Lean text for the theorems of `file` that start at the source lines `lines`, as a list of blocks
    (kind, text) with kind `head`, `ctx`, `scope` or `thm`; and the lines that were not found."""
    path = pathlib.Path(local_root(root, file)) / file
    entries = cc.parse(path)
    source = cc.strip_comments(path.read_text(errors='ignore').splitlines())
    wanted, found = set(int(l) for l in lines), set()
    blocks = []
    for k, entry in enumerate(entries):
        if entry[0] in ('ctx', 'scope'):
            if entry[0] == 'ctx' and re.search(r'\bin\s*$', entry[1]):
                # a command that ends with `in` applies to the next command of the source file; it is kept
                # only when that command is a theorem that is taken
                after = entries[k + 1] if k + 1 < len(entries) else ('', '')
                if not (after[0] == 'thm' and after[2] in wanted):
                    continue
            blocks.append((entry[0], entry[1]))
        elif entry[0] == 'thm' and entry[2] in wanted:
            proof = proof_check.proof_text(source, entry[2] - 1)
            if proof is None or ':= by sorry' not in entry[1]:
                continue
            text = entry[1].replace(entry[3] + '_gln' + str(k), entry[3], 1)
            head, _, tail = text.rpartition(':= by sorry')
            blocks.append(('thm', '\n' + head.rstrip() + ' ' + proof.lstrip() + tail + '\n'))
            found.add(entry[2])
    names = []
    for kind, text in blocks:
        for m in OPENED.finditer(text):
            for n in m.group(1).split():
                if n in ('hiding', 'renaming', 'in', 'scoped'):
                    break
                if re.match(r"^[A-Za-z_][\w.'!?]*$", n):
                    names.append(n)
    declared = [('ctx', f'namespace {n} end {n}') for n in dict.fromkeys(names)]
    # the base library and the proof are both built with maxSynthPendingDepth 3 (their lakefiles); a file that
    # leaves it at the default of Lean can fail in a proof that was written under it
    head = 'import Mathlib\nset_option autoImplicit false\nset_option maxSynthPendingDepth 3\n'
    return [('head', head)] + declared + blocks, sorted(wanted - found)


def render(blocks):
    return '\n'.join(text for _, text in blocks) + '\n'


def clean(blocks, mathlib, work):
    """Compile; drop the commands of the context that fail; compile again. Returns (blocks, compiles, first errors)."""
    work = pathlib.Path(work); work.parent.mkdir(parents=True, exist_ok=True)
    log = ''
    for _ in range(8):
        work.write_text(render(blocks))
        res = subprocess.run(['lake', 'env', 'lean', '-DmaxErrors=200', str(work)], cwd=mathlib, capture_output=True, text=True)
        log = res.stdout + res.stderr
        bad = {int(l) for l in ERROR.findall(log)}
        sorry = 'declaration uses' in log and 'sorry' in log
        if not bad:
            return blocks, not sorry, 'uses sorry' if sorry else ''
        drop, line = set(), 1
        for k, (kind, text) in enumerate(blocks):
            span = range(line, line + text.count('\n') + 1)
            if kind == 'ctx' and any(l in bad for l in span):
                drop.add(k)
            line += text.count('\n') + 1
        if not drop:                      # what fails is a theorem or the structure of the file
            break
        blocks = [b for k, b in enumerate(blocks) if k not in drop]
    else:
        work.write_text(render(blocks))
    return blocks, False, ' | '.join(l for l in log.splitlines() if ': error' in l)[:400]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('root'); ap.add_argument('file', nargs='?'); ap.add_argument('lines', nargs='?')
    ap.add_argument('--out'); ap.add_argument('--cards'); ap.add_argument('--out-dir'); ap.add_argument('--mathlib')
    a = ap.parse_args()
    if a.cards:
        by = {}
        for l in gzip.open(a.cards, 'rt'):
            c = json.loads(l)
            if c.get('proof_standalone'):
                by.setdefault(c['file'], []).append(c['line_start'])
        missing = failed = 0
        for file, lines in sorted(by.items()):
            blocks, lost = take(a.root, file, lines)
            missing += len(lost)
            target = pathlib.Path(a.out_dir) / file
            target.parent.mkdir(parents=True, exist_ok=True)
            if a.mathlib:
                blocks, ok, _ = clean(blocks, a.mathlib, target)
                failed += not ok
            target.write_text(render(blocks))
        print(f'{len(by)} files, {sum(len(v) for v in by.values()) - missing} theorems written, {missing} not cut out'
              + (f', {failed} files do not compile' if a.mathlib else ''), file=sys.stderr)
        return
    blocks, lost = take(a.root, a.file, a.lines.split(','))
    status = 0
    if lost:
        print('not found or not cut out: lines ' + ', '.join(map(str, lost)), file=sys.stderr); status = 1
    if a.mathlib:
        blocks, ok, errors = clean(blocks, a.mathlib, a.out or '/tmp/gleaner_take.lean')
        print('compiles' if ok else 'does not compile: ' + errors, file=sys.stderr)
        status = status or (0 if ok else 1)
    if a.out:
        pathlib.Path(a.out).write_text(render(blocks))
        print(f'wrote {a.out}' + ('' if a.mathlib else '; not compiled: give --mathlib <built Mathlib> to compile it'), file=sys.stderr)
    else:
        sys.stdout.write(render(blocks))
    sys.exit(status)


if __name__ == '__main__':
    main()
