"""Gleaner, step 2 (check): decide with the Lean compiler which theorem statements of a
project stand on the public library alone (carry cost 0).

For every .lean file of the project the script writes a skeleton: the file's
context commands (open, namespace, section, end, variable, universe, notation,
set_option, include, omit) and every theorem or lemma statement with its proof
replaced by `sorry`. Definitions, instances and proofs of the project are left
out, and the only import is `import Mathlib`. Lean then elaborates the skeletons.
A statement that elaborates without an error mentions nothing that the project
defines, so it can be used elsewhere without bringing any project definition.

The project itself is never built. Only the public library has to be compiled.

Section variables. Lean keeps a `variable` whose type failed to elaborate and
then hides the errors of every statement that uses it. Two guards catch this.
(1) A statement counts as `ok` only when Lean reports "declaration uses sorry"
for it; a statement whose error was hidden gets "this tactic is never executed"
instead and is `fail`. (2) After Lean has run, the script marks the section
variables that are tied to a project definition (a binder that failed, a binder
whose type mentions such a variable, every variable named in an instance binder
that failed), and a statement that uses one of them is `fail`.

Usage:
  python compile_check_statements.py <src root> <mathlib dir> <work dir> <out csv> [file list] [files per batch]

  <src root>         folder that holds the top-level source folders of the project
  <mathlib dir>      a Mathlib checkout at the revision the project pins, with its
                     build cache (`lake exe cache get`)
  <work dir>         scratch folder for the skeleton batches and Lean's output; a run
                     that was interrupted continues from the batches already done
  <out csv>          the result table
  [file list]        optional: a text file with one source path per line, relative to
                     <src root>; only these files are checked (for a random sample)
  [files per batch]  optional: number of source files per Lean process, default 40

The elaboration options in HEADER are those of the project under study; adjust
them when a project uses different ones.

Columns of the output: layer, file, line, name, status, error
  layer   the top-level source folder
  status  ok       the statement elaborates against Mathlib alone
          fail     Lean reports an error inside the statement (first message kept),
                   or the statement uses a section variable tied to a project definition
          unknown  Lean reported neither an error nor the `sorry` warning for it
          skipped  the statement has no top-level `:=` (pattern-matching form)
"""
import concurrent.futures
import csv
import pathlib
import re
import subprocess
import sys

MOD = r'(?:@\[[^\]]*\]\s*)*(?:(?:public|private|protected|noncomputable|scoped|local|unsafe|partial|nonrec|meta)\s+)*'
THM = re.compile(r'^(\s*)' + MOD + r'(theorem|lemma)\s+([^\s:({\[⦃]+)')
CONTEXT = re.compile(
    r'^(open|namespace|section|end|variable|universe|noncomputable section|set_option|include|omit|'
    r'(?:local |scoped )?(?:notation|infixl|infixr|infix|prefix|postfix))\b')
PREFIX_IN = re.compile(r'^(open|set_option|omit|include)\b.*\bin\s*$')
MESSAGE = re.compile(r'^[^\n:]+:(\d+):\d+: (error|warning)(?:\([^)\n]*\))?: ([^\n]*)', re.M)
OPEN, CLOSE = '([{⦃⟨', ')]}⦄⟩'
HEADER = ['import Mathlib', 'set_option autoImplicit false', 'set_option relaxedAutoImplicit false',
          'set_option maxSynthPendingDepth 3', 'set_option maxHeartbeats 400000', '']
STATEMENT_BATCH = 40          # files per batch; pass a sixth argument to change it
TOK = re.compile(r"[A-Za-z_Ͱ-Ͽᴀ-ᶿ\U0001d400-\U0001d7ff][A-Za-z0-9_'.!?Ͱ-Ͽᴀ-ᶿ₀-ₜ\U0001d400-\U0001d7ff]*")


def top_level_assign(text):
    """Position of the `:=` that ends the statement: the first one outside every
    bracket that does not belong to a `let` or `have` inside the statement."""
    depth = pending = 0
    for k, ch in enumerate(text):
        if ch in OPEN:
            depth += 1
        elif ch in CLOSE:
            depth = max(0, depth - 1)
        elif depth == 0 and ch in 'lh' and re.match(r'(let|have)\s', text[k:k + 5]) \
                and (k == 0 or not (text[k - 1].isalnum() or text[k - 1] in "_'.")):
            pending += 1
        elif ch == ':' and depth == 0 and text[k:k + 2] == ':=':
            if pending:
                pending -= 1
            else:
                return k
    return -1


def strip_comments(lines):
    """Blank out block comments, doc comments and line comments; keep the line count."""
    out, depth = [], 0
    for line in lines:
        res, k = '', 0
        while k < len(line):
            two = line[k:k + 2]
            if two == '/-':
                depth += 1
                k += 2
            elif two == '-/' and depth:
                depth -= 1
                k += 2
            elif depth:
                k += 1
            elif two == '--':
                break
            else:
                res += line[k]
                k += 1
        out.append(res.rstrip())
    return out


def split_command(text):
    """One `variable` per binder and one `open` per namespace, so that a failing
    part can be removed alone."""
    flat = ' '.join(t.strip() for t in text)
    if flat.startswith('variable'):
        parts, depth, start = [], 0, None
        for k, ch in enumerate(flat):
            if ch in OPEN:
                if depth == 0:
                    start = k
                depth += 1
            elif ch in CLOSE and depth:
                depth -= 1
                if depth == 0:
                    parts.append(flat[start:k + 1])
        return ['variable ' + p for p in parts] or [flat]
    m = re.match(r'^open( scoped)?((?: [A-Za-z_][\w.]*)+)$', flat)
    if m:
        return ['open' + (m.group(1) or '') + ' ' + n for n in m.group(2).split()]
    return ['\n'.join(text)]


def parse(path):
    """A file as a list of entries: ('ctx', text), ('scope', text) or ('thm', text, source line, name).
    A statement that cannot be cut out is ('skip', '', source line, name)."""
    lines = strip_comments(path.read_text(errors='ignore').splitlines())
    entries, scopes, pending = [], [], []
    in_mutual = 0
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        m = THM.match(line)
        if m:
            name = m.group(3)
            j, sig = i, line
            cut = top_level_assign(sig)
            while cut < 0 and not re.search(r'\bwhere\s*$', lines[j]) \
                    and not lines[j].lstrip().startswith('|') and j + 1 < len(lines) and j - i < 80:
                j += 1
                sig += '\n' + lines[j]
                cut = top_level_assign(sig)
            if cut < 0:
                entries.append(('skip', '', i + 1, name))
            else:
                rest = sig[:cut].split(name, 1)[1]
                new = name + '_gln' + str(len(entries))
                text = '\n'.join(pending + ['theorem ' + new + rest.rstrip() + ' := by sorry'])
                entries.append(('thm', text, i + 1, name))
            pending = []
            i = j + 1
            continue
        if line[:1] not in (' ', '\t') and s:
            if s.startswith('@['):
                i += 1
                continue
            if s.startswith('mutual'):
                in_mutual += 1
            elif PREFIX_IN.match(s):
                pending.append(s)
                i += 1
                continue
            elif CONTEXT.match(s):
                if s == 'end' and in_mutual:
                    in_mutual -= 1
                else:
                    j, text = i, [line]
                    while j + 1 < len(lines) and lines[j + 1][:1] in (' ', '\t') and lines[j + 1].strip():
                        j += 1
                        text.append(lines[j])
                    if re.match(r'^(namespace|section|noncomputable section)\b', s):
                        last = s.split()[-1]
                        scopes.append('' if last == 'section' else last)
                        word = 'namespace ' if s.startswith('namespace') else 'section '
                        entries.append(('scope', word + scopes[-1]))
                    elif s.startswith('end'):
                        if scopes:
                            scopes.pop()
                            entries.append(('scope', s))
                    else:
                        entries.extend(('ctx', t) for t in split_command(text))
                    i = j
            pending = []
        i += 1
    entries.extend(('scope', 'end ' + name) for name in reversed(scopes))
    return entries


def lean(path, mathlib):
    log = path.with_suffix('.log')
    if not log.exists():
        res = subprocess.run(['lake', 'env', 'lean', '-DmaxErrors=100000000', str(path)],
                             cwd=mathlib, capture_output=True, text=True)
        log.write_text(res.stdout + res.stderr)
    errors, sorries, hidden = {}, set(), set()
    for msg in MESSAGE.finditer(log.read_text()):
        ln, kind, text = int(msg.group(1)), msg.group(2), msg.group(3)
        if kind == 'error':
            errors.setdefault(ln, text)
        elif 'declaration uses' in text and 'sorry' in text:
            sorries.add(ln)
        elif 'never executed' in text:
            hidden.add(ln)
    return errors, sorries, hidden


def write_batch(path, batch, parsed):
    """Write one batch file; return [(file index, entry index, first line, last line)]."""
    body, where = list(HEADER), []
    for f in batch:
        body.append(f'section GLN_F{f}')
        for e, entry in enumerate(parsed[f]):
            if entry[0] == 'skip':
                continue
            first = len(body) + 1
            body.extend(entry[1].split('\n'))
            where.append((f, e, first, len(body)))
            if entry[0] == 'thm':
                body.append('')
        body.append(f'end GLN_F{f}')
        body.append('')
    path.write_text('\n'.join(body) + '\n')
    return where


def tokens(text):
    return {t.split('.')[0] for t in TOK.findall(text)}


def tied_variables(entries, failed):
    """For each statement of one file, the section variables in scope that are tied
    to a project definition: a binder that failed, a binder whose type mentions such
    a variable, and every variable named in an instance binder that failed.
    Returns {entry index: set of names}."""
    scopes, result = [[set(), set()]], {}          # per scope: declared names, tied names
    for e, entry in enumerate(entries):
        kind, text = entry[0], entry[1]
        if kind == 'scope':
            if text.startswith('end'):
                if len(scopes) > 1:
                    scopes.pop()
            else:
                scopes.append([set(), set()])
        elif kind == 'ctx' and text.startswith('variable '):
            binder = text[len('variable '):].strip()
            inner = binder[1:-1]
            declared = set().union(*(s[0] for s in scopes))
            tied = set().union(*(s[1] for s in scopes))
            if ':' in inner and binder[0] != '[' or (binder[0] == '[' and re.match(r'^\s*\w+\s*:', inner)):
                lhs, rhs = inner.split(':', 1)
                names = set(lhs.split())
                scopes[-1][0] |= names
                if e in failed or tokens(rhs) & tied:
                    scopes[-1][1] |= names
            elif binder[0] == '[':
                if e in failed or tokens(inner) & tied:
                    scopes[-1][1] |= tokens(inner) & declared
        elif kind == 'thm':
            result[e] = set().union(*(s[1] for s in scopes))
    return result


def binds(text, name):
    """True when the statement binds `name` itself, which hides the section variable."""
    n = re.escape(name)
    if re.search(r'[\(\{\[⦃](?:[^:\(\)\{\}\[\]⦃⦄]*\s)?' + n + r'(?:\s[^:\(\)\{\}\[\]⦃⦄]*)?\s*:(?!=)', text):
        return True
    for m in re.finditer(r'(?:∀|∃!?|fun|λ|∑|∏|⨆|⨅|∫)\s+([^:,↦∈(){}\[\]]*)[:,↦∈]', text):
        if name in m.group(1).split():
            return True
    return False


def main(root, mathlib, work, out, file_list='', per_batch=STATEMENT_BATCH):
    root, mathlib, work = pathlib.Path(root), pathlib.Path(mathlib), pathlib.Path(work)
    work.mkdir(parents=True, exist_ok=True)
    if file_list:
        files = [root / line.strip() for line in pathlib.Path(file_list).read_text().splitlines() if line.strip()]
    else:
        files = sorted(p for layer in sorted(root.iterdir()) if layer.is_dir() for p in layer.rglob('*.lean'))
    per_batch = int(per_batch)
    parsed = [parse(f) for f in files]
    batches = [range(i, min(i + per_batch, len(files))) for i in range(0, len(files), per_batch)]

    def one(kb):
        k, batch = kb
        path = work / f'statements_{k:03d}.lean'
        where = write_batch(path, batch, parsed)
        errors, sorries, hidden = lean(path, mathlib)
        failed = {}
        for f, e, first, last in where:
            if parsed[f][e][0] == 'ctx' and any(x in errors for x in range(first, last + 1)):
                failed.setdefault(f, set()).add(e)
        tied = {f: tied_variables(parsed[f], failed.get(f, set())) for f in batch}
        rows = []
        for f, e, first, last in where:
            if parsed[f][e][0] != 'thm':
                continue
            text = parsed[f][e][1]
            errs = [errors[x] for x in range(first, last + 1) if x in errors]
            used = sorted(n for n in tokens(text) & tied[f].get(e, set()) if not binds(text, n))
            if errs:
                status, err = 'fail', errs[0][:200]
            elif used:
                status, err = 'fail', 'section variable tied to a project definition: ' + ' '.join(used)
            elif any(x in hidden for x in range(first, last + 1)):
                status, err = 'fail', 'statement not elaborated: an error is hidden by a failed section variable'
            elif any(x in sorries for x in range(first, last + 1)):
                status, err = 'ok', ''
            else:
                status, err = 'unknown', ''
            rows.append((f, parsed[f][e][2], parsed[f][e][3], status, err))
        rows.extend((f, entry[2], entry[3], 'skipped', '') for f in batch for entry in parsed[f] if entry[0] == 'skip')
        print(f'batch {k} done', flush=True)
        return rows

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        rows = [r for part in pool.map(one, enumerate(batches)) for r in part]
    rows.sort()
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['layer', 'file', 'line', 'name', 'status', 'error'])
        for f, line, name, status, err in rows:
            rel = str(files[f].relative_to(root))
            w.writerow([rel.split('/')[0], rel, line, name, status, err])


if __name__ == '__main__':
    main(*sys.argv[1:7])
