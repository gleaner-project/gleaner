"""Run the compile check and the constants pass over a whole artifact on Modal.

The image holds the Lean toolchain, the pinned Mathlib with its compiled cache, and the
artifact's source at a pinned commit. Each container checks one chunk of files with
compile_check_statements.py and statement_constants.py and writes two CSV files to a
Modal volume. Chunks that already have results are not run again.

Deploy:   modal deploy scripts/run_on_modal.py
Start:    python scripts/run_on_modal.py start
Export:   python scripts/run_on_modal.py export
Collect:  modal volume get <volume> <artifact id>/ <local folder>

The Modal app is named by GLEANER_APP (default gleaner) and the volume by GLEANER_VOLUME (default: the app name).

Full run of the overlap check and of the proofs put back: the function `both`, one call per
chunk of standalone statements (see its docstring).

`start` sends every chunk as its own call, so a chunk that the platform interrupts is run
again by itself and the others are not affected. `export` writes statements.jsonl, the text
of every standalone statement with its library constants, to the volume.
"""
import csv
import json
import os
import pathlib
import shutil
import subprocess
import time

import modal

ARTIFACT_REPO = 'https://github.com/leanprover-community/riemann-hypothesis'
ARTIFACT_COMMIT = '0ca81d6329f57a9987329221c974350bdc370e4d'
ARTIFACT_ID = 'riemann-hypothesis-alpoge-0ca81d6'
# GLEANER_MATHLIB and GLEANER_APP let the same file be deployed a second time against another
# commit of the base library, for example the newest one.
MATHLIB_COMMIT = os.environ.get('GLEANER_MATHLIB', '31ce06eaadf4a200c0e1407c5f10953cf606b8f8')
APP_NAME = os.environ.get('GLEANER_APP', 'gleaner')
VOLUME_NAME = os.environ.get('GLEANER_VOLUME', APP_NAME)
FILES_PER_CHUNK = 1000
FILES_PER_BATCH = 100


def fetch(repo, commit, folder):
    return (f'git init -q {folder} && cd {folder} && git remote add origin {repo} '
            f'&& git fetch -q --depth 1 origin {commit} && git checkout -q FETCH_HEAD')


image = (
    modal.Image.debian_slim(python_version='3.11')
    .apt_install('git', 'curl', 'ca-certificates')
    .run_commands('curl -sSf https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh '
                  '| sh -s -- -y --default-toolchain none')
    .env({'PATH': '/root/.elan/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'})
    .run_commands(fetch('https://github.com/leanprover-community/mathlib4', MATHLIB_COMMIT, '/opt/mathlib4'),
                  'cd /opt/mathlib4 && lake exe cache get',
                  'cd /opt/mathlib4 && echo "import Mathlib" > /tmp/probe.lean && lake env lean /tmp/probe.lean')
    .run_commands(fetch(ARTIFACT_REPO, ARTIFACT_COMMIT, '/opt/artifact'))
    .add_local_dir(pathlib.Path(__file__).resolve().parent, '/opt/gleaner/scripts', ignore=['__pycache__'])
)
app = modal.App(APP_NAME)
volume = modal.Volume.from_name(VOLUME_NAME, create_if_missing=True)
SRC = '/opt/artifact/src'
OUT = pathlib.Path('/out') / ARTIFACT_ID


@app.function(image=image, cpu=2, memory=8192, timeout=3 * 3600, volumes={'/out': volume},
              retries=1, max_containers=64)
def check(label: str, files: list[str]):
    """Check one chunk of files; write check_<label>.csv and constants_<label>.csv."""
    done = OUT / f'constants_{label}.csv'
    if done.exists():
        return label, 'kept'
    work = pathlib.Path('/tmp') / f'work_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    scripts = '/opt/gleaner/scripts/'
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    subprocess.run(['python', scripts + 'statement_constants.py', SRC, '/opt/mathlib4', str(work / 'constants'),
                    str(work / 'check.csv'), str(work / 'constants.csv'), str(work / 'files.txt'),
                    str(FILES_PER_BATCH)], check=True)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(work / 'check.csv', OUT / f'check_{label}.csv')
    shutil.copy(work / 'constants.csv', done)
    volume.commit()
    return label, 'done'


@app.function(image=image, cpu=2, memory=16384, timeout=3 * 3600, volumes={'/out': volume},
              retries=1, max_containers=64)
def overlap(label: str, files: list[str], only: list):
    """Library search and one-step automation for standalone statements; write overlap_<label>.csv.

    `only` restricts the pass to a list of [file, line]; an empty list means every standalone statement."""
    work = pathlib.Path('/tmp') / f'overlap_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    scripts = '/opt/gleaner/scripts/'
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    checked = time.time()
    command = ['python', scripts + 'overlap_check.py', SRC, '/opt/mathlib4', str(work / 'overlap'),
               str(work / 'check.csv'), str(work / 'overlap.csv'), str(work / 'files.txt'), '13']
    if only:
        (work / 'only.json').write_text(json.dumps(only))
        command.append(str(work / 'only.json'))
    subprocess.run(command, check=True)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(work / 'overlap.csv', OUT / f'overlap_{label}.csv')
    volume.commit()
    logs = sorted((work / 'overlap').glob('*.log'))
    seconds = {'compile_check': round(checked - began), 'overlap_check': round(time.time() - checked)}
    return label, 'done', logs[0].read_text()[:1500] if logs else '', seconds


@app.function(image=image, cpu=2, memory=16384, timeout=3 * 3600, volumes={'/out': volume},
              retries=1, max_containers=64)
def proofs(label: str, files: list[str], only: list):
    """Put the proofs of standalone statements back and compile; write proof_<label>.csv."""
    work = pathlib.Path('/tmp') / f'proof_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    scripts = '/opt/gleaner/scripts/'
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    subprocess.run(['python', scripts + 'proof_check.py', SRC, '/opt/mathlib4', str(work / 'proof'),
                    str(work / 'check.csv'), str(work / 'proof.csv'), str(work / 'files.txt'), '13',
                    str(work / 'only.json')], check=True)
    rows = list(csv.DictReader(open(work / 'proof.csv')))
    return label, rows, round(time.time() - began)


@app.function(image=image, cpu=2, memory=16384, timeout=5 * 3600, volumes={'/out': volume},
              retries=1, max_containers=100)
def both(label: str, files: list[str], only: list):
    """One chunk of the full run: the overlap check and the proofs put back, for standalone statements.

    `only` restricts both passes to a list of [file, line]; an empty list means every standalone
    statement of the files. Writes full/overlap_<label>.csv, full/proof_<label>.csv and
    full/seconds_<label>.json to the volume. A pass whose file is there is not run again."""
    out = OUT / 'full'
    done = out / f'seconds_{label}.json'
    if done.exists():
        return label, 'kept', json.loads(done.read_text())
    work = pathlib.Path('/tmp') / f'both_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    restrict = [str(work / 'only.json')] if only else []
    scripts = '/opt/gleaner/scripts/'
    seconds = {'statements': len(only), 'files': len(files)}
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    seconds['compile_check'] = round(time.time() - began)
    out.mkdir(parents=True, exist_ok=True)
    for name, script in (('overlap', 'overlap_check.py'), ('proof', 'proof_check.py')):
        target = out / f'{name}_{label}.csv'
        if target.exists():
            continue
        began = time.time()
        subprocess.run(['python', scripts + script, SRC, '/opt/mathlib4', str(work / name), str(work / 'check.csv'),
                        str(work / f'{name}.csv'), str(work / 'files.txt'), '13'] + restrict, check=True)
        seconds[name] = round(time.time() - began)
        shutil.copy(work / f'{name}.csv', target)
        volume.commit()
    done.write_text(json.dumps(seconds))
    volume.commit()
    return label, 'done', seconds


@app.function(image=image, cpu=2, memory=16384, timeout=5 * 3600, volumes={'/out': volume},
              retries=1, max_containers=100)
def proofs_again(label: str, files: list[str], only: list, tag: str = 'proof2'):
    """The proofs put back, alone, for one chunk; writes full/<tag>_<label>.csv. A chunk that has its file is not run again."""
    out = OUT / 'full'
    target = out / f'{tag}_{label}.csv'
    if target.exists():
        return label, 'kept', {}
    work = pathlib.Path('/tmp') / f'{tag}_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    scripts = '/opt/gleaner/scripts/'
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    middle = time.time()
    subprocess.run(['python', scripts + 'proof_check.py', SRC, '/opt/mathlib4', str(work / 'proof'), str(work / 'check.csv'),
                    str(work / 'proof.csv'), str(work / 'files.txt'), '13', str(work / 'only.json')], check=True)
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(work / 'proof.csv', target)
    volume.commit()
    return label, 'done', {'statements': len(only), 'compile_check': round(middle - began), 'proof': round(time.time() - middle)}


@app.function(image=image, cpu=2, memory=16384, timeout=5 * 3600, volumes={'/out': volume},
              retries=1, max_containers=100)
def axioms_again(label: str, files: list[str], only: list, tag: str = 'axioms'):
    """The proofs put back with `#print axioms` after each theorem; writes full/<tag>_<label>.csv
    with a column `axioms`. A chunk that has its file is not run again."""
    out = OUT / 'full'
    target = out / f'{tag}_{label}.csv'
    if target.exists():
        return label, 'kept', {}
    work = pathlib.Path('/tmp') / f'{tag}_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    scripts = '/opt/gleaner/scripts/'
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    middle = time.time()
    subprocess.run(['python', scripts + 'proof_check.py', SRC, '/opt/mathlib4', str(work / 'proof'), str(work / 'check.csv'),
                    str(work / 'proof.csv'), str(work / 'files.txt'), '13', str(work / 'only.json')],
                   check=True, env=dict(os.environ, GLEANER_AXIOMS='1'))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(work / 'proof.csv', target)
    volume.commit()
    return label, 'done', {'statements': len(only), 'compile_check': round(middle - began), 'proof': round(time.time() - middle)}


@app.function(image=image, cpu=2, memory=16384, timeout=2 * 3600, max_containers=100)
def take_check(label: str, picks: list, clean: bool = True, debug: bool = False, root: str = ''):
    """Check gleaner_take.py: each pick is [file, [lines]]; the file it writes for the pick is compiled on its own.
    With clean, the script removes the commands of the context that fail. Returns [file, lines, compiles, message,
    number of theorems written] for each pick."""
    import re
    work = pathlib.Path('/tmp') / f'take_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    out = []
    for k, (file, lines) in enumerate(picks):
        path = work / f'take_{k:04d}.lean'
        made = subprocess.run(['python', '/opt/gleaner/scripts/gleaner_take.py', root or SRC, file, ','.join(map(str, lines)), '--out', str(path)]
                              + (['--mathlib', '/opt/mathlib4'] if clean else []), capture_output=True, text=True)
        names = re.findall(r'(?m)^theorem\s+([^\s:({\[⦃]+)', path.read_text()) if path.exists() else []
        if clean:
            out.append([file, lines, made.returncode == 0 and len(names) == len(lines), made.stderr.strip()[:300], len(names)])
            if debug:
                res = subprocess.run(['lake', 'env', 'lean', '-DmaxErrors=100', str(path)], cwd='/opt/mathlib4', capture_output=True, text=True)
                out[-1] += [path.read_text() if path.exists() else '', (res.stdout + res.stderr)[:3000]]
            continue
        res = subprocess.run(['lake', 'env', 'lean', '-DmaxErrors=100', str(path)], cwd='/opt/mathlib4', capture_output=True, text=True)
        log = res.stdout + res.stderr
        errors = re.findall(r'(?m)^[^\n:]*:\d+:\d+: error(?:\([^)\n]*\))?: (.*)$', log)
        out.append([file, lines, not errors and len(names) == len(lines), ' | '.join(errors[:2])[:300], len(names)])
    return label, out


@app.function(image=image, cpu=2, memory=16384, timeout=3 * 3600, volumes={'/out': volume}, max_containers=100)
def overlap_again(label: str, files: list[str], only: list, heartbeats: int = 400000):
    """The overlap check again for a few statements, with a larger budget for each tactic; writes full/overlap2_<label>.csv."""
    out = OUT / 'full'
    target = out / f'overlap2_{label}.csv'
    if target.exists():
        return label, 'kept', {}
    work = pathlib.Path('/tmp') / f'overlap2_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    scripts = '/opt/gleaner/scripts/'
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    subprocess.run(['python', scripts + 'overlap_check.py', SRC, '/opt/mathlib4', str(work / 'overlap'), str(work / 'check.csv'),
                    str(work / 'overlap.csv'), str(work / 'files.txt'), '13', str(work / 'only.json')], check=True,
                   env=dict(os.environ, GLEANER_OVERLAP_HEARTBEATS=str(heartbeats)))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(work / 'overlap.csv', target)
    volume.commit()
    return label, 'done', {'statements': len(only), 'seconds': round(time.time() - began)}


@app.function(image=image, cpu=2, memory=16384, timeout=3600, max_containers=8)
def inspect_proof(label: str, files: list[str], only: list):
    """Put the proofs of a few statements back and return, for each, the proof as compiled and every error in it.

    For reading why a proof fails. The returned text is source of the artifact: read it, do not publish it."""
    import re
    work = pathlib.Path('/tmp') / f'inspect_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    scripts = '/opt/gleaner/scripts/'
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    subprocess.run(['python', scripts + 'proof_check.py', SRC, '/opt/mathlib4', str(work / 'proof'),
                    str(work / 'check.csv'), str(work / 'proof.csv'), str(work / 'files.txt'), '100',
                    str(work / 'only.json')], check=True)
    out = []
    rows = list(csv.DictReader(open(work / 'proof.csv')))
    for lean in sorted((work / 'proof').glob('*.lean')):
        lines = lean.read_text().split('\n')
        log = lean.with_suffix('.log').read_text()
        messages = re.findall(r'^[^\n:]+:(\d+):\d+: (error|warning)[^:\n]*: ([^\n]*)', log, re.M)
        for r in rows:
            hits = [i for i, l in enumerate(lines) if re.search(r'(theorem|lemma)\s+' + re.escape(r['name']) + r'_gln\d+', l)]
            for i in hits:
                j = i + 1
                while j < len(lines) and j < i + 60 and not re.match(r'\s*(@\[|theorem|lemma|end GLN_F|section GLN_F)', lines[j]):
                    j += 1
                errors = [(int(l) - i, kind, text[:160]) for l, kind, text in messages if i < int(l) <= j]
                if errors or r['proof'] == 'compiles':
                    out.append({'name': r['name'], 'file': r['file'], 'line': r['line'], 'proof': r['proof'],
                                'text': '\n'.join(lines[i:j])[:1800], 'messages': errors[:10]})
    return label, out


@app.function(image=image, cpu=2, memory=16384, timeout=3600, max_containers=8)
def attempt(label: str, files: list[str], only: list, given: dict):
    """Compile standalone statements with the given proofs in place of the original ones."""
    work = pathlib.Path('/tmp') / f'attempt_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    (work / 'only.json').write_text(json.dumps(only))
    (work / 'given.json').write_text(json.dumps(given))
    scripts = '/opt/gleaner/scripts/'
    began = time.time()
    subprocess.run(['python', scripts + 'compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    subprocess.run(['python', scripts + 'proof_check.py', SRC, '/opt/mathlib4', str(work / 'proof'),
                    str(work / 'check.csv'), str(work / 'proof.csv'), str(work / 'files.txt'), '13',
                    str(work / 'only.json'), str(work / 'given.json')], check=True)
    rows = list(csv.DictReader(open(work / 'proof.csv')))
    return label, rows, round(time.time() - began)


@app.function(image=image, cpu=2, memory=8192, timeout=3 * 3600, volumes={'/out': volume},
              retries=1, max_containers=64)
def recheck(label: str, files: list[str]):
    """The statement check alone, for a deployment against another commit of the base library."""
    work = pathlib.Path('/tmp') / f'recheck_{label}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    (work / 'files.txt').write_text('\n'.join(files) + '\n')
    began = time.time()
    subprocess.run(['python', '/opt/gleaner/scripts/compile_check_statements.py', SRC, '/opt/mathlib4', str(work / 'check'),
                    str(work / 'check.csv'), str(work / 'files.txt'), str(FILES_PER_BATCH)], check=True)
    rows = [{k: r[k] for k in ('file', 'line', 'name', 'status')} for r in csv.DictReader(open(work / 'check.csv'))]
    return label, rows, round(time.time() - began)


@app.function(image=image, timeout=3600, volumes={'/out': volume})
def list_chunks():
    """Split every Lean file of the artifact into chunks; skip chunks that have results."""
    root = pathlib.Path(SRC)
    files = sorted(str(p.relative_to(root)) for p in root.rglob('*.lean'))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'files.txt').write_text('\n'.join(files) + '\n')
    volume.commit()
    chunks = [(f'{k:03d}', files[i:i + FILES_PER_CHUNK])
              for k, i in enumerate(range(0, len(files), FILES_PER_CHUNK))]
    return [c for c in chunks if not (OUT / f'constants_{c[0]}.csv').exists()]


@app.function(image=image, cpu=2, memory=8192, timeout=3600, volumes={'/out': volume})
def export_statements():
    """Write the text of every standalone statement, with its library constants, to statements.jsonl."""
    import re
    import sys
    sys.path.insert(0, '/opt/gleaner/scripts')
    import compile_check_statements as cc
    csv.field_size_limit(10 ** 9)
    ok, constants = {}, {}
    for f in sorted(OUT.glob('check_[0-9]*.csv')):
        for row in csv.DictReader(open(f)):
            if row['status'] == 'ok':
                ok.setdefault(row['file'], {})[int(row['line'])] = row['name']
    for f in sorted(OUT.glob('constants_[0-9]*.csv')):
        for row in csv.DictReader(open(f)):
            constants[(row['file'], int(row['line']))] = row['constants']
    count = 0
    with open(OUT / 'statements.jsonl', 'w') as out:
        for name in sorted(ok):
            for entry in cc.parse(pathlib.Path(SRC) / name):
                if entry[0] == 'thm' and entry[2] in ok[name]:
                    text = re.sub(r'_gln\d+', '', entry[1], count=1).replace(' := by sorry', '')
                    out.write(json.dumps({'file': name, 'line': entry[2], 'name': entry[3],
                                          'statement': ' '.join(text.split()),
                                          'constants': constants.get((name, entry[2]), '')},
                                         ensure_ascii=False) + '\n')
                    count += 1
    volume.commit()
    return count


@app.function(image=image, cpu=2, memory=4096, timeout=600, max_containers=4, scaledown_window=600)
def source_tool(op: str, args: dict):
    """Search or read the source of the consolidated version, for the agent test with the raw repository.

    op 'grep': a regular expression (grep -E) over the .lean files; at most 5 lines per file and max_results lines
    in all. op 'read': lines of one file. Returns source text; used only by the agent test."""
    if op == 'grep':
        pattern = str(args.get('pattern') or '')[:200]
        k = min(max(int(args.get('max_results') or 20), 1), 50)
        if not pattern:
            return {'error': 'empty pattern'}
        res = subprocess.run(['grep', '-rnIE', '--include=*.lean', '-m', '5', '-e', pattern, '.'], cwd=SRC,
                             capture_output=True, text=True, timeout=300)
        lines = res.stdout.splitlines()
        return {'matches_total': len(lines), 'matches_shown': min(k, len(lines)),
                'lines': [ln[2:][:240] for ln in lines[:k]], 'error': res.stderr[:300] if res.returncode > 1 else ''}
    if op == 'read':
        path = (pathlib.Path(SRC) / str(args.get('file') or '')).resolve()
        if not str(path).startswith(SRC + '/') or not path.is_file():
            return {'error': 'no such file; give the path relative to src, as grep shows it'}
        text = path.read_text(errors='ignore').split('\n')
        start = max(int(args.get('start') or 1), 1)
        count = min(max(int(args.get('count') or 40), 1), 80)
        return {'file': args.get('file'), 'start': start, 'total_lines': len(text), 'lines': text[start - 1:start - 1 + count]}
    return {'error': 'unknown op'}


@app.function(image=image, cpu=2, memory=16384, timeout=1800, max_containers=16)
def bridge(item: dict):
    """Compile a bridge theorem: from the statement of a card, taken as the hypothesis `card`, to a formal statement of a need.

    item: key, file, line (of the card), hyp (the card's statement as a proposition), statement (binders and type of the
    need), proof (tactics). The theorem is compiled in the context of the card's file (its open, namespace and variable
    commands), against the base library alone. Returns whether it compiles without sorry, the axioms, whether `card` was
    used, and the errors."""
    import re
    import sys
    import tempfile
    sys.path.insert(0, '/opt/gleaner/scripts')
    import compile_check_statements as cc
    entries = cc.parse(pathlib.Path(SRC) / item['file'])
    idx = next((i for i, e in enumerate(entries) if e[0] == 'thm' and e[2] == item['line']), None)
    if idx is None:
        return {'key': item['key'], 'compiles': False, 'errors': ['card statement not found in its file']}
    prefix = [ln.strip() for ln in entries[idx][1].split('\n') if cc.PREFIX_IN.match(ln.strip())]
    body = list(cc.HEADER) + ['section GLN_B']
    body += [e[1] for e in entries[:idx] if e[0] in ('ctx', 'scope')]
    start = len(body) + 1
    body += prefix + [f"theorem gleaner_bridge (card : {item['hyp']})", f"    {item['statement']} := by"]
    body += ['  ' + ln for ln in item['proof'].strip('\n').split('\n')]
    end = len(body)
    body += ['', '#print axioms gleaner_bridge']
    body += [e[1] for e in entries[idx + 1:] if e[0] == 'scope']
    body.append('end GLN_B')
    path = pathlib.Path(tempfile.mkdtemp()) / 'Bridge.lean'
    path.write_text('\n'.join(body) + '\n')
    res = subprocess.run(['lake', 'env', 'lean', str(path)], cwd='/opt/mathlib4', capture_output=True, text=True, timeout=1500)
    log = res.stdout + res.stderr
    msgs = [(int(m.group(1)), m.group(2), m.group(3)) for m in cc.MESSAGE.finditer(log)]
    errors = [f'line {ln - start + 1}: {t}' for ln, kind, t in msgs if kind == 'error' and start <= ln <= end + 2]
    uses_sorry = any('declaration uses' in t and 'sorry' in t for ln, kind, t in msgs if start <= ln <= end)
    unused = any('`card`' in t and ('unused variable' in t or 'not explicitly referenced' in t)
                 for ln, kind, t in msgs if start <= ln <= end)
    m = re.search(r"gleaner_bridge' depends on axioms: \[([^\]]*)\]", log)
    axioms = [a.strip() for a in m.group(1).split(',')] if m else ([] if 'does not depend on any axioms' in log else None)
    ok = not errors and not uses_sorry and axioms is not None and 'sorryAx' not in axioms
    return {'key': item['key'], 'compiles': ok, 'errors': errors[:8], 'uses_sorry': uses_sorry, 'axioms': axioms,
            'card_unused': unused, 'log_tail': log[-1200:]}


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['start']:
        todo = modal.Function.from_name(APP_NAME, 'list_chunks').remote()
        function = modal.Function.from_name(APP_NAME, 'check')
        for label, chunk in todo:
            print(label, function.spawn(label, chunk).object_id)
    elif sys.argv[1:] == ['export']:
        print(modal.Function.from_name(APP_NAME, 'export_statements').remote(), 'statements')
