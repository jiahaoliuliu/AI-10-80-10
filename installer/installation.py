"""Plan before writing and preserve each replaced directory."""
from hashlib import sha256
from pathlib import Path
import shutil
import tempfile

from .agents import target
from .catalog import ROOT, TOOLS


def check_path(path):
    for part in (path, *path.parents):
        if part.is_symlink() or getattr(part, 'is_junction', lambda: False)():
            raise ValueError(f'Refusing linked path: {part}')
        if part.exists() and not part.is_dir():
            raise ValueError(f'Expected directory: {part}')


def snapshot(folder, source=False):
    check_path(folder)
    if not folder.exists():
        return None
    files = {}

    def scan(directory):
        for path in directory.iterdir():
            if source and (path.name.startswith('.') or path.name == '__pycache__'
                           or path.suffix in ('.pyc', '.pyo')):
                continue
            if path.is_symlink() or getattr(path, 'is_junction', lambda: False)():
                raise ValueError(f'Refusing linked file: {path}')
            if path.is_dir():
                scan(path)
            elif path.is_file():
                files[path.relative_to(folder)] = sha256(path.read_bytes()).digest()
            else:
                raise ValueError(f'Unsupported file: {path}')

    scan(folder)
    return files


def plan(catalog, selected, agents, local):
    for tool in sorted({t for n in selected for t in catalog[n]['tools']}):
        label, commands, hint = TOOLS[tool]
        if not any(shutil.which(c) for c in commands):
            print(f'Warning: {label} not found. {hint}')
    jobs = []
    destinations = set()
    for name, reason in selected.items():
        src = ROOT / 'skills' / name
        new = snapshot(src, source=True)
        if not new or Path('SKILL.md') not in new:
            raise ValueError(f'Missing SKILL.md for {name}')
        lines = (src / 'SKILL.md').read_text(encoding='utf-8').splitlines()
        if lines[0:1] != ['---'] or '---' not in lines[1:]:
            raise ValueError(f'Missing front matter for {name}')
        header = lines[1:lines.index('---', 1)]
        if f'name: {name}' not in header or not any(
                line.startswith('description:') and line[12:].strip() for line in header):
            raise ValueError(f'Invalid metadata for {name}')
        for agent in agents:
            dest = target(agent, name, local)
            old = snapshot(dest)
            resolved = dest.resolve()
            sources = ROOT / 'skills'
            if (resolved in destinations or sources in resolved.parents
                    or resolved in ROOT.parents or resolved == ROOT):
                raise ValueError(f'Overlapping destination: {dest}')
            destinations.add(resolved)
            status = 'install' if old is None else 'identical' if old == new else 'conflict'
            print(f'{agent} {name} ({reason}) — {status} -> {dest}')
            if status == 'conflict':
                check_path(dest.parent.parent / 'skill-backups')
                for path in sorted(old.keys() | new.keys()):
                    if old.get(path) != new.get(path):
                        change = 'add' if path not in old else 'remove' if path not in new else 'change'
                        print(f'  {change} {path}')
            jobs.append((agent, src, dest, new, old))
    return jobs


def install(src, dest, new, old):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        staged = Path(tmp) / src.name
        for path in new:
            (staged / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src / path, staged / path, follow_symlinks=False)
        if snapshot(staged) != new or snapshot(dest) != old:
            raise ValueError(f'Files changed since preview. Retry {src.name}.')
        backup = None
        if old is not None:
            base = dest.parent.parent / 'skill-backups'
            check_path(base)
            base.mkdir(exist_ok=True)
            backup = Path(tempfile.mkdtemp(dir=base)) / src.name
            dest.rename(backup)
            print(f'Backup: {backup}')
        try:
            staged.rename(dest)
        except OSError:
            if backup and not dest.exists():
                backup.rename(dest)
            raise
        print(f'Installed {dest}')


def run(catalog, jobs, args, confirm):
    pending = []
    blocked = set()
    for agent, src, dest, new, old in jobs:
        if old == new:
            continue
        missing = [n for n in catalog[src.name]['dependencies']['required']
                   if (agent, n) in blocked]
        if missing:
            print(f'Blocked {dest} by skipped dependencies: {", ".join(missing)}')
        elif old is None or args.force or (not args.yes and not args.dry_run
                                         and confirm(f'Back up and replace {dest}?')):
            pending.append((src, dest, new, old))
            continue
        else:
            print(f'Skipping modified copy: {dest}')
        blocked.add((agent, src.name))
    print(f'{len(pending)} planned, {len(jobs)-len(pending)} skipped')
    if args.dry_run or not pending:
        return
    if not args.yes and not confirm('Apply these changes?'):
        print('Cancelled')
        return
    for job in pending:
        install(*job)
