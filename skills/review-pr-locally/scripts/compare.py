"""Read the committed path inventory for two exact Git commits. No checkout or fetch."""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


def inventory(repo, target, head):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_ALLOW_PROTOCOL='', GIT_TERMINAL_PROMPT='0')

    def git(*args):
        result = subprocess.run(
            ['git', '--no-optional-locks', '--no-lazy-fetch', '--no-replace-objects',
             '-C', str(repo), *args], env=env, stdin=subprocess.DEVNULL,
            capture_output=True, timeout=60)
        if result.returncode:
            raise ValueError(f'Cannot complete {args[0]}. Check Git support, objects and history.')
        return result.stdout

    for oid in (target, head):
        if not re.fullmatch(r'(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})', oid):
            raise ValueError('Supply full commit IDs for both endpoints.')
        if git('cat-file', '-t', oid).strip() != b'commit' or git(
                'rev-parse', '--verify', oid).strip().decode() != oid.lower():
            raise ValueError('Expected an exact commit.')
    if git('rev-parse', '--is-shallow-repository').strip() != b'false':
        raise ValueError('Shallow history. Verify the baseline before comparing.')
    bases = git('merge-base', '--all', target, head).decode().splitlines()
    if len(bases) != 1:
        raise ValueError('A unique merge base is required.')
    raw = git('diff-tree', '--no-commit-id', '-r', '-M', '--raw', '-z',
              '--no-ext-diff', '--no-textconv', '--ignore-submodules=none',
              bases[0], head, '--')
    entries = iter(raw.split(b'\0'))
    changes = []
    for header in entries:
        if not header:
            break
        before, after, _, _, status = header[1:].decode('ascii').split()
        path = os.fsdecode(next(entries))
        item = dict(status=status, old_mode=before, new_mode=after, path=path)
        if status[0] in 'RC':
            item['old_path'] = path
            item['path'] = os.fsdecode(next(entries))
        changes.append(item)
    return dict(target=target, head=head, merge_base=bases[0],
                count=len(changes), changes=changes)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path)
    parser.add_argument('target')
    parser.add_argument('head')
    # Once a repository is supplied, treat the remaining arguments as data.
    args = parser.parse_args(['--', *sys.argv[1:]] if len(sys.argv) == 4 else None)
    try:
        print(json.dumps(inventory(args.repo, args.target, args.head), indent=2))
    except (OSError, ValueError, subprocess.TimeoutExpired, StopIteration) as error:
        parser.exit(1, f'Inventory unavailable: {error}\n')
