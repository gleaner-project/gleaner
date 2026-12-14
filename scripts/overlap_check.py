"""Check whether a standalone statement is already within reach of the library.

Pass after compile_check_statements.py. For every statement that the first pass marked
`ok`, the placeholder proof is replaced by a fixed list of library tactics, tried in order:
library search (`exact?`), then one step of general automation (`simp`, `grind`, `aesop`,
`omega`, `norm_num`). Each tactic gets its own time budget, and a tactic that runs out of
time does not stop the next one. Lean decides. The library theorems in the proof that closed
the statement are recorded. A proof that uses another statement of the same batch is not
counted, because it says nothing about the library.

Usage:
    python overlap_check.py <src root> <mathlib dir> <work dir> <compile check csv> <out csv>
                            [file list] [files per batch] [json list of [file, line] to restrict to]

Output columns: file, line, name, closed_by (tactic name or empty), library_lemmas (library
theorems, instances left out, used by the proof that closed it, separated by spaces), error (first error other
than "nothing closed it").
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

# Heartbeats each tactic may use; the environment variable GLEANER_OVERLAP_HEARTBEATS overrides the default.
HEARTBEATS = os.environ.get('GLEANER_OVERLAP_HEARTBEATS', '100000')
MACRO = '''set_option maxHeartbeats HEARTBEATS
open Lean Elab Tactic Meta in
elab "gln_try " tag:str : tactic => do
  let g ← getMainGoal
  let self := ((← Term.getDeclName?).getD Name.anonymous)
  let attempts : List (String × Syntax) := [
    ("exact?", ← `(tactic| exact?)),
    ("simp", ← `(tactic| (simp; done))),
    ("grind", ← `(tactic| grind)),
    ("aesop", ← `(tactic| aesop)),
    ("omega", ← `(tactic| omega)),
    ("norm_num", ← `(tactic| (norm_num; done)))]
  let s ← saveState
  for (label, stx) in attempts do
    let closed ← tryCatchRuntimeEx
      (withCurrHeartbeats do
        evalTactic stx
        return (← getGoals).isEmpty)
      (fun _ => pure false)
    if closed then
      let e ← instantiateMVars (mkMVar g)
      let env ← getEnv
      let thms := e.getUsedConstants.filter fun c =>
        match env.find? c with
        | some (.thmInfo _) => true
        | _ => false
      -- A proof that leans on another statement of the same batch says nothing about the library.
      let sibling := thms.any fun c => (env.getModuleIdxFor? c).isNone && !self.isPrefixOf c
      if !sibling then
        let lib ← (thms.filter fun c => (env.getModuleIdxFor? c).isSome).filterM fun c =>
          return !(← isInstance c)
        let names := lib.foldl (init := "") fun acc c => acc ++ " " ++ toString c
        logInfo m!"GLN_BY|{tag.getString}|{label}|{names}"
        return
    s.restore
  throwError "GLN_NONE"'''
MESSAGE = re.compile(r'^[^\n:]+:(\d+):\d+: (error|warning)[^:\n]*: ([^\n]*)', re.M)
CLOSED = re.compile(r'^GLN_BY\|(\d+)\|([^|\n]*)\|([^\n]*)', re.M)


def main(root, mathlib, work, check, out, file_list='', per_batch=25, only=''):
    root, mathlib, work = pathlib.Path(root), pathlib.Path(mathlib), pathlib.Path(work)
    work.mkdir(parents=True, exist_ok=True)
    restrict = {(f, int(l)) for f, l in json.loads(pathlib.Path(only).read_text())} if only else None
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
    per_batch = int(per_batch)
    batches = [range(i, min(i + per_batch, len(names))) for i in range(0, len(names), per_batch)]
    macro_lines = MACRO.replace('HEARTBEATS', HEARTBEATS, 1).split('\n')

    def one(kb):
        k, batch = kb
        path = work / f'overlap_{k:03d}.lean'
        where = cc.write_batch(path, batch, parsed)
        lines = path.read_text().split('\n')
        spans = []
        for f, e, first, last in where:
            entry = parsed[f][e]
            if entry[0] != 'thm' or entry[2] not in ok[names[f]]:
                continue
            i = last - 1
            while i >= first - 1 and ':= by sorry' not in lines[i]:
                i -= 1
            if i >= first - 1:
                lines[i] = lines[i].replace(':= by sorry', f':= by gln_try "{len(spans)}"')
                spans.append((first, last, names[f], entry[2]))
        head = len(cc.HEADER)
        lines[head:head] = macro_lines
        shift = len(macro_lines)
        path.write_text('\n'.join(lines))
        cc.lean(path, mathlib)
        log = path.with_suffix('.log').read_text()
        errors_at = [(int(l), text) for l, kind, text in MESSAGE.findall(log) if kind == 'error']
        closed = {int(i): (by.strip(), ' '.join(lemmas.split())) for i, by, lemmas in CLOSED.findall(log)}
        rows = []
        for i, (first, last, name, line) in enumerate(spans):
            by, lemmas = closed.get(i, ('', ''))
            errors = [text for l, text in errors_at if first + shift <= l <= last + shift and 'GLN_NONE' not in text]
            rows.append((name, line, ok[name][line], by, lemmas, errors[0][:200] if errors and not by else ''))
        print(f'batch {k} done', flush=True)
        return rows

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        rows = sorted(r for part in pool.map(one, enumerate(batches)) for r in part)
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['file', 'line', 'name', 'closed_by', 'library_lemmas', 'error'])
        w.writerows(rows)


if __name__ == '__main__':
    main(*sys.argv[1:9])
