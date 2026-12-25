"""Discover clients without launching them or reading credentials."""
import os
from pathlib import Path
import shutil


def config(agent):
    key, default = ('CODEX_HOME', '.codex') if agent == 'codex' else ('CLAUDE_CONFIG_DIR', '.claude')
    value = os.getenv(key)
    path = Path(value).expanduser() if value else Path.home() / default
    if not path.is_absolute():
        raise ValueError(f'{key} must be absolute')
    return path


def choose(args):
    if args.agent and args.agent != 'all':
        return [args.agent]
    found = [agent for agent, cmd in [('codex', 'codex'), ('claude-code', 'claude')]
             if config(agent).is_dir() or shutil.which(cmd)]
    if not found:
        raise ValueError('No agent detected. Specify --agent codex or --agent claude-code.')
    if len(found) == 1 or args.agent == 'all':
        return found
    if args.yes or args.dry_run:
        raise ValueError('Multiple agents found. Specify --agent codex, claude-code or all.')
    answer = input('Choose agent (' + ', '.join(found) + ', all): ').strip()
    if answer == 'all':
        return found
    if answer not in found:
        raise ValueError('Unknown selection. No changes made.')
    return [answer]


def target(agent, name, local):
    if local:
        base = Path.cwd() / ('.agents' if agent == 'codex' else '.claude')
    elif agent == 'claude-code':
        base = config(agent)
    else:
        # Keep updating a pre-existing Codex installation in its original location.
        legacy = config(agent)
        standard = Path.home() / '.agents'
        old = legacy / 'skills' / name
        new = standard / 'skills' / name
        if old.exists() and new.exists() and not old.samefile(new):
            raise ValueError(f'Duplicate Codex copies of {name}: {old} and {new}')
        if new.exists():
            base = standard
        elif old.exists() or old.is_symlink() or os.getenv('CODEX_HOME'):
            base = legacy
        else:
            base = standard
    return base / 'skills' / name
