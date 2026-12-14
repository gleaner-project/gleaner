"""Gleaner, step 1 (list): list every theorem and lemma of a Lean project.

For each declaration the script records its location, name, docstring and
statement, and a text-based pre-check of whether the statement mentions a name
that the project itself defines.

Usage: python enumerate_declarations.py <src root> <out csv>
       <src root> holds the top-level source folders of the project.

The pre-check is textual and only an approximation. A statement is flagged
portable when (1) no identifier in it, and no namespace part of its own name,
is a name that the project defines with def / structure / class / abbrev /
inductive / opaque / axiom, and (2) it uses no section variable whose type, or
whose instance binder, mentions such a name. The authoritative check is the
compiler-based one in compile_check_statements.py; the text flag is kept so
that the two can be compared.
"""
import csv
import pathlib
import re
import sys

MOD = r'(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|scoped|local|unsafe|partial)\s+)*'
DEF = re.compile(r'^\s*' + MOD + r'(def|structure|class|abbrev|inductive|opaque|axiom|instance)\s+([^\s:({\[⦃]+)')
THM = re.compile(r'^\s*' + MOD + r'(theorem|lemma)\s+([^\s:({\[⦃]+)')
TOK = re.compile(r"[A-Za-z_Ͱ-Ͽᴀ-ᶿ\U0001d400-\U0001d7ff][A-Za-z0-9_'.!?Ͱ-Ͽᴀ-ᶿ₀-ₜ\U0001d400-\U0001d7ff]*")
BINDER = re.compile(r'[\(\{\[⦃]([^\(\)\{\}\[\]⦃⦄]*)[\)\}\]⦄]')


OPEN, CLOSE = '([{⦃⟨', ')]}⦄⟩'


def top_level_assign(text):
    """Position of the first `:=` outside every bracket, or -1."""
    depth = 0
    for k, ch in enumerate(text):
        if ch in OPEN:
            depth += 1
        elif ch in CLOSE:
            depth = max(0, depth - 1)
        elif ch == ':' and depth == 0 and text[k:k + 2] == ':=':
            return k
    return -1


def project_names(files):
    names = set()
    for f in files:
        for line in f.read_text(errors='ignore').splitlines():
            m = DEF.match(line)
            if m and m.group(1) != 'instance':
                last = m.group(2).split('.')[-1]
                if len(last) >= 2:
                    names.add(last)
    return names


def mentions(text, names):
    return any(p in names for t in TOK.findall(text) for p in t.split('.'))


def variable_binders(text, names):
    """Names that a `variable` line ties to a project definition."""
    bound = set()
    for m in BINDER.finditer(text):
        inner = m.group(1)
        if ':' in inner:
            lhs, rhs = inner.split(':', 1)
            if mentions(rhs, names):
                bound.update(lhs.split())
        elif m.group(0)[0] == '[' and mentions(inner, names):
            toks = TOK.findall(inner)
            bound.update(t for t in toks[1:] if len(t) <= 3 or t[0].isupper())
    return bound


def comment_mask(lines):
    """For each line, True when the line starts inside a block comment."""
    mask, depth = [], 0
    for line in lines:
        mask.append(depth > 0)
        k = 0
        while k < len(line) - 1:
            two = line[k:k + 2]
            if two == '/-':
                depth += 1
                k += 2
            elif two == '-/' and depth:
                depth -= 1
                k += 2
            elif two == '--' and not depth:
                break
            else:
                k += 1
    return mask


def scan(root, layer, names, rows):
    for f in sorted((root / layer).rglob('*.lean')):
        lines = f.read_text(errors='ignore').splitlines()
        in_comment = comment_mask(lines)
        stack = [set()]
        i = 0
        while i < len(lines):
            line = lines[i]
            s = line.strip()
            if re.match(r'^(section|namespace)\b', s):
                stack.append(set())
            elif re.match(r'^end\b', s) and len(stack) > 1:
                stack.pop()
            elif s.startswith('variable') or s.startswith('omit'):
                j, text = i, line
                while j + 1 < len(lines) and lines[j + 1][:1] in (' ', '\t') and lines[j + 1].strip():
                    j += 1
                    text += ' ' + lines[j]
                b = variable_binders(text, names)
                if s.startswith('omit'):
                    for scope in stack:
                        scope.difference_update(b)
                else:
                    stack[-1].update(b)
            m = None if in_comment[i] else THM.match(line)
            if m:
                name = m.group(2)
                j, sig = i, line
                cut = top_level_assign(sig)
                while cut < 0 and not re.search(r'\bwhere\s*$', lines[j]) \
                        and not lines[j].lstrip().startswith('|') and j + 1 < len(lines) and j - i < 80:
                    j += 1
                    sig += '\n' + lines[j]
                    cut = top_level_assign(sig)
                sig = (sig[:cut] if cut >= 0 else sig).rstrip()
                k = i - 1
                while k >= 0 and (lines[k].strip().startswith('@[') or lines[k].strip() == ''):
                    k -= 1
                doc = ''
                if k >= 0 and lines[k].rstrip().endswith('-/'):
                    d = k
                    while d >= 0 and '/--' not in lines[d]:
                        d -= 1
                    doc = ' '.join(x.strip() for x in lines[max(d, 0):k + 1])
                    doc = doc.replace('/--', '').replace('-/', '').strip()
                body = sig.split(name, 1)[1] if name in sig else sig
                bound = set().union(*stack)
                uses_var = any(t.split('.')[0] in bound for t in TOK.findall(body))
                uses_def = mentions(body, names) or any(p in names for p in name.split('.')[:-1])
                rows.append({
                    'layer': layer,
                    'file': str(f.relative_to(root)),
                    'line': i + 1,
                    'name': name,
                    'private': int(bool(re.search(r'\bprivate\b', line))),
                    'has_doc': int(bool(doc)),
                    'uses_project_def': int(uses_def),
                    'uses_project_variable': int(uses_var),
                    'portable': int(not uses_def and not uses_var),
                    'sig_lines': sig.count('\n') + 1,
                    'doc': doc[:8000],
                    'signature': re.sub(r'\s+', ' ', sig)[:4000],
                })
            i += 1


def main(root, out):
    root = pathlib.Path(root)
    layers = [p.name for p in sorted(root.iterdir()) if p.is_dir()]
    files = [f for layer in layers for f in (root / layer).rglob('*.lean')]
    names = project_names(files)
    rows = []
    for layer in layers:
        scan(root, layer, names, rows)
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print('project-defined names:', len(names))
    for layer in layers:
        r = [x for x in rows if x['layer'] == layer]
        n = len(r)
        print(layer, 'files', len(list((root / layer).rglob('*.lean'))), 'declarations', n,
              'with doc', sum(x['has_doc'] for x in r),
              'private', sum(x['private'] for x in r),
              'uses project def', sum(x['uses_project_def'] for x in r),
              'uses project variable only', sum(x['uses_project_variable'] and not x['uses_project_def'] for x in r),
              'portable', sum(x['portable'] for x in r),
              'portable with doc', sum(x['portable'] and x['has_doc'] for x in r))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
