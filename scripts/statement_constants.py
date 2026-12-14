"""List the library constants that each standalone statement mentions.

Second pass after compile_check_statements.py. For every statement that the first pass
marked `ok`, Lean elaborates the statement again against Mathlib alone and reports the
constants that occur in its type, each with the module that defines it. The result is a
compiler-derived record of which library notions a statement is about; object tags and
library-area tags are computed from it without a language model.

Usage:
    python statement_constants.py <src root> <mathlib dir> <work dir> <compile check csv> <out csv> [file list] [files per batch]

Output columns: file, line, name, constants (space separated `Constant@Module`).
"""
import concurrent.futures
import csv
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import compile_check_statements as cc  # noqa: E402

COMMAND = '''open Lean Elab Command in
elab "#gln_consts " id:ident tag:str : command => do
  let env ← getEnv
  let n ← liftCoreM <| realizeGlobalConstNoOverload id
  let some ci := env.find? n | return
  let line := ci.type.getUsedConstants.foldl (init := "") fun acc c =>
    acc ++ " " ++ toString c ++ "@" ++ toString ((env.getModuleFor? c).getD .anonymous)
  logInfo m!"GLN|{tag.getString}|{line}"
'''
NEW_NAME = re.compile(r'^theorem ([^\s:({\[⦃]+)', re.M)
REPORT = re.compile(r'GLN\|(\d+):(\d+)\|([^\n]*)')


def main(root, mathlib, work, check, out, file_list='', per_batch=100):
    root, mathlib, work = pathlib.Path(root), pathlib.Path(mathlib), pathlib.Path(work)
    work.mkdir(parents=True, exist_ok=True)
    ok = {}
    for row in csv.DictReader(open(check)):
        if row['status'] == 'ok':
            ok.setdefault(row['file'], {})[int(row['line'])] = row['name']
    names = sorted(ok)
    if file_list:
        listed = {line.strip() for line in pathlib.Path(file_list).read_text().splitlines()}
        names = [n for n in names if n in listed]
    files = [root / n for n in names]
    parsed = [cc.parse(f) for f in files]
    per_batch = int(per_batch)
    batches = [range(i, min(i + per_batch, len(files))) for i in range(0, len(files), per_batch)]

    def one(kb):
        k, batch = kb
        path = work / f'constants_{k:03d}.lean'
        where = cc.write_batch(path, batch, parsed)
        lines = path.read_text().split('\n')
        for f, e, first, last in reversed(where):
            entry = parsed[f][e]
            if entry[0] != 'thm' or entry[2] not in ok[names[f]]:
                continue
            new = NEW_NAME.search(entry[1])
            if new:
                lines.insert(last, f'#gln_consts {new.group(1)} "{f}:{entry[2]}"')
        head = len(cc.HEADER)
        lines[head:head] = COMMAND.split('\n')
        path.write_text('\n'.join(lines))
        cc.lean(path, mathlib)
        rows = []
        for f, line, consts in REPORT.findall(path.with_suffix('.log').read_text()):
            rows.append((names[int(f)], int(line), ok[names[int(f)]][int(line)], consts.strip()))
        print(f'batch {k} done', flush=True)
        return rows

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        rows = sorted(r for part in pool.map(one, enumerate(batches)) for r in part)
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['file', 'line', 'name', 'constants'])
        w.writerows(rows)


if __name__ == '__main__':
    main(*sys.argv[1:8])
