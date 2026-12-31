"""Modal app of the usefulness test (usefulness_test.py): compiles a fact with or without theorems of the catalogue in the file.

    modal deploy scripts/usefulness_lean.py

A theorem of the catalogue is put into the file as an established theorem, in its own section and with the variables, options and
notation that its source file declares before it, under the name gleaner_card_1 or gleaner_card_2. Its proof is replaced by
`sorry`, because it was checked with the artifact. The fact follows outside that section, so it reads the same with and without them."""
import os
import pathlib
import subprocess
import sys

import modal

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), '/opt/gleaner/scripts']
import run_on_modal as base  # noqa: E402

image = base.image.add_local_python_source('run_on_modal')
app = modal.App(os.environ.get('GLEANER_USEFULNESS_APP', 'gleaner-usefulness'))
SRC = base.SRC

@app.function(image=image, cpu=2, memory=16384, timeout=1200, max_containers=40, scaledown_window=240)
def lean(item: dict):
    import re, tempfile
    sys.path.insert(0, '/opt/gleaner/scripts')
    import compile_check_statements as cc
    body = list(cc.HEADER); ranges = []
    for i, (file, line) in enumerate(item.get('cards') or [], 1):
        entries = cc.parse(pathlib.Path(SRC) / file)
        idx = next(k for k, e in enumerate(entries) if e[0] == 'thm' and e[2] == line)
        body += [f'section GLN_C{i}'] + [e[1] for e in entries[:idx] if e[0] in ('ctx', 'scope')]
        body = '\n'.join(body).split('\n'); a = len(body) + 1
        body += [re.sub(r'(^|\n)theorem [^\s:({\[⦃]+', lambda m: f'{m.group(1)}theorem _root_.gleaner_card_{i}', entries[idx][1], count=1)]
        body = '\n'.join(body).split('\n'); ranges.append((a, len(body)))
        body += [e[1] for e in entries[idx + 1:] if e[0] == 'scope'] + [f'end GLN_C{i}', '']
    body = '\n'.join(body).split('\n')
    start = len(body) + 1
    if item['mode'] == 'signature':
        body += [f'#check @gleaner_card_{i}' for i in range(1, len(item['cards']) + 1)]
    else:
        body += [f"theorem gleaner_fact {item['statement']} := by"] + ['  ' + x for x in item['proof'].strip('\n').split('\n')]
    end = len(body)
    body += ['', '#print axioms gleaner_fact'] if item['mode'] == 'fact' else ['']
    p = pathlib.Path(tempfile.mkdtemp()) / 'Fact.lean'; p.write_text('\n'.join(body) + '\n')
    try:
        r = subprocess.run(['lake', 'env', 'lean', '-DmaxErrors=100000', str(p)], cwd='/opt/mathlib4', capture_output=True, text=True, timeout=900)
    except subprocess.TimeoutExpired:
        return {'compiles': False, 'errors': ['Lean did not finish within 900 seconds'], 'axioms': None, 'log': ''}
    log = r.stdout + r.stderr
    msgs = []   # whole messages, with their continuation lines
    for ln in log.split('\n'):
        m = re.match(r'^[^\n:]+:(\d+):\d+: (?:(error|warning|info)(?:\([^)\n]*\))?: )?(.*)', ln)
        if m: msgs.append([int(m.group(1)), m.group(2) or 'info', m.group(3)])
        elif msgs: msgs[-1][2] += '\n' + ln
    before = [t for l, k, t in msgs if k == 'error' and any(a <= l <= z for a, z in ranges)]  # an `open` of a namespace that only the artifact has is no error here
    errors = [f'line {l - start + 1}: {t[:700]}' for l, k, t in msgs if k == 'error' and start <= l <= end + 2]
    sorry = any('declaration uses' in t and 'sorry' in t for l, k, t in msgs if start <= l <= end)
    m = re.search(r"gleaner_fact' depends on axioms: \[([^\]]*)\]", log)
    axioms = [a.strip() for a in m.group(1).split(',')] if m else ([] if 'does not depend on any axioms' in log else None)
    out = {'errors': errors[:6], 'errors_before': before[:2], 'uses_sorry': sorry, 'errors_in_context': sum(1 for l, k, t in msgs if k == 'error' and l < start), 'axioms': axioms, 'compiles': not errors and not before}
    if item['mode'] == 'signature': out['signature'] = [x.strip() for x in re.findall(r'^@?gleaner_card_\d+ :.*?(?=^@?gleaner_card_|^/tmp|\Z)', log, re.M | re.S)]
    return out
