"""Repeat the case: build the project with its axiom, replace the axiom by the theorem, and build it again.

Usage:
    python reproduce.py [folder]        (default: sigreg-vfe-correspondence-lean; the project is cloned when the folder does not exist)

It needs git and elan, the installer of Lean; elan then fetches the version of Lean that the project pins. The script writes
result.json next to itself: for each theorem of the project, the axioms it rests on before and after.
"""
import json
import os
import re
import shutil
import subprocess
import sys

REPO, COMMIT = 'https://github.com/FabioArnez/sigreg-vfe-correspondence-lean', 'f413148'
HERE = os.path.dirname(os.path.abspath(__file__))
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}
AXIOM = '''axiom hadamard_det_le_prod_diag {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : A.PosSemidef) : A.det ≤ ∏ i, A i i'''


def run(*command, folder):
    r = subprocess.run(command, cwd=folder, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{" ".join(command)} failed:\n{(r.stdout + r.stderr)[-3000:]}')
    return r.stdout + r.stderr


def audit(folder):
    """Build the project, run its own list of `#print axioms`, and return the axioms of each theorem."""
    run('lake', 'build', folder=folder)
    text = ' '.join(run('lake', 'env', 'lean', 'AxiomAudit.lean', folder=folder).split())
    found = {name: [a.strip() for a in listed.split(',')] for name, listed in re.findall(r"'([^ ]+)' depends on axioms: \[([^\]]*)\]", text)}
    found.update({name: [] for name in re.findall(r"'([^ ]+)' does not depend on any axioms", text)})
    return found


def replace_the_axiom(folder):
    """Add the theorem to the project and put it in the place of the axiom; the statement stays as it is."""
    with open(os.path.join(HERE, 'HadamardDiag.lean'), encoding='utf-8') as fh:
        theorem = fh.read()
    with open(os.path.join(folder, 'SIGRegAIF', 'HadamardDiag.lean'), 'w', encoding='utf-8') as fh:
        fh.write(theorem)
    path = os.path.join(folder, 'SIGRegAIF', 'Axioms.lean')
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    if AXIOM not in text:
        sys.exit('The axiom is not in the project in the expected form.')
    text = text.replace(AXIOM, AXIOM.replace('axiom', 'theorem', 1) + ' :=\n  Gleaner.det_le_prod_diag_of_posSemidef A hA')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text.replace('import Mathlib\n', 'import Mathlib\nimport SIGRegAIF.HadamardDiag\n', 1))


def main():
    for tool in ('git', 'lake'):
        if not shutil.which(tool):
            sys.exit(f'{tool} is missing. lake comes with elan: https://github.com/leanprover/elan')
    folder = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'sigreg-vfe-correspondence-lean')
    if not os.path.exists(folder):
        run('git', 'clone', REPO, folder, folder=HERE)
        run('git', 'checkout', COMMIT, folder=folder)
        run('lake', 'exe', 'cache', 'get', folder=folder)
    before = audit(folder)
    replace_the_axiom(folder)
    after = audit(folder)
    alone = {k: sum(set(a) <= STANDARD for a in v.values()) for k, v in (('before', before), ('after', after))}
    with open(os.path.join(HERE, 'result.json'), 'w', encoding='utf-8') as fh:
        json.dump({'project': REPO, 'commit': COMMIT, 'lean': open(os.path.join(folder, 'lean-toolchain')).read().strip(),
                   'theorems_of_the_project': len(after), 'rest_on_the_standard_axioms_alone': alone,
                   'rest_on_another_axiom_before': sorted(n for n, a in before.items() if set(a) - STANDARD),
                   'rest_on_another_axiom_after': sorted(n for n, a in after.items() if set(a) - STANDARD),
                   'axioms_before': before, 'axioms_after': after}, fh, indent=1, ensure_ascii=False)
        fh.write('\n')
    print(f'{len(after)} theorems; on the standard axioms of Lean alone: {alone["before"]} before, {alone["after"]} after')


if __name__ == '__main__':
    main()
