"""Checks that the repository is ready to publish.

Run from the root of the repository: python scripts/check_release.py
It uses no model and no network. It fails when
  - a fact of results/facts.json names a source file that does not exist;
  - a tracked text file holds something that looks like a key or token;
  - a tracked text file holds an absolute path of a personal machine;
  - a local secrets file is not ignored by git.
"""
import json
import os
import re
import subprocess
import sys

TEXT = ('.md', '.txt', '.py', '.json', '.csv', '.yml', '.yaml', '.cff', '.js', '.toml', '.cfg', '.lean')
KEY = re.compile(r'(hf_[A-Za-z0-9]{30,}|sk-or-v1-[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{32,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16})')
LOCAL_PATH = re.compile(r'(/Users/[A-Za-z0-9._-]+/|C:\\\\Users\\\\|/home/[a-z][a-z0-9_-]*/(?!runner))')


def tracked_files():
    try:
        out = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout
        return [f for f in out.splitlines() if f]
    except (OSError, subprocess.CalledProcessError):
        files = []
        for d, dirs, names in os.walk('.'):
            dirs[:] = [x for x in dirs if not x.startswith('.') and x not in ('_to_delete', 'work', '__pycache__')]
            files += [os.path.join(d, n)[2:] for n in names]
        return files


def main():
    problems = []
    facts = json.load(open('results/facts.json', encoding='utf-8'))['facts']
    for f in facts:
        src = f.get('source', '')
        if src and not os.path.exists(src):
            problems.append(f'fact {f["id"]}: source {src} does not exist')
    for path in tracked_files():
        if not path.endswith(TEXT) or not os.path.isfile(path) or os.path.getsize(path) > 20_000_000:
            continue
        text = open(path, encoding='utf-8', errors='ignore').read()
        if KEY.search(text):
            problems.append(f'{path}: holds something that looks like a key or token')
        m = LOCAL_PATH.search(text)
        if m and path != 'scripts/check_release.py':
            problems.append(f'{path}: holds a local path ({m.group(0)})')
    for secret in ('config.env', '.env'):
        if os.path.exists(secret):
            r = subprocess.run(['git', 'check-ignore', '-q', secret])
            if r.returncode != 0:
                problems.append(f'{secret} exists and is not ignored by git')
    print(f'facts: {len(facts)}; problems: {len(problems)}')
    for p in problems:
        print('  ' + p)
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
