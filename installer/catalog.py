"""Catalog validation and dependency-first selection."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ('codex', 'claude-code')
STAGES = ('first-10', 'middle-80', 'final-10')
TOOLS = {
    'git': ('Git', ('git',), 'History, worktrees, commits and pushes need Git. Use a checkout with Git available.'),
    'gh': ('GitHub CLI', ('gh',), 'Use another authorized integration for PRs. If unavailable, prepare draft text locally or skip optional summaries.'),
    'jira': ('Jira CLI', ('acli', 'jira'), 'Use Jira MCP, an authorized API or manual ticket details.'),
}


def load():
    entries = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))['skills']
    result = {}
    for item in entries:
        name = item['name']
        if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', name) or name in result:
            raise ValueError(f'Invalid or duplicate skill: {name}')
        if item['status'] not in ('approved', 'experimental'):
            raise ValueError(f'Unknown status for {name}')
        if not item['agents'] or not set(item['agents']) <= set(AGENTS):
            raise ValueError(f'Invalid agents for {name}')
        if not set(item['tools']) <= set(TOOLS):
            raise ValueError(f'Unknown tool for {name}')
        if not item['placements'] or not item['title'].strip():
            raise ValueError(f'Missing placement or title for {name}')
        for p in item['placements']:
            if p['stage'] not in STAGES or type(p['step']) is not int or p['step'] < 1:
                raise ValueError(f'Invalid placement for {name}')
        deps = item['dependencies']
        if not all(isinstance(deps[k], list) for k in ('required', 'optional')):
            raise ValueError(f'Invalid dependencies for {name}')
        result[name] = item

    done = set()

    def check(name, path):
        if name in path:
            raise ValueError('Dependency cycle: ' + ' -> '.join(path + [name]))
        if name not in result:
            raise ValueError('Unknown dependency: ' + ' -> '.join(path + [name]))
        if name in done:
            return
        deps = result[name]['dependencies']
        for child in deps['required'] + deps['optional']:
            check(child, path + [name])
        done.add(name)

    for name in result:
        check(name, [])
    return result


def listing(catalog, markdown=False):
    for stage in STAGES:
        steps = sorted({p['step'] for i in catalog.values() for p in i['placements']
                        if p['stage'] == stage})
        for step in steps:
            print(f'{"## " if markdown else ""}{stage} · Step {step}\n')
            for name, item in catalog.items():
                if {'stage': stage, 'step': step} in item['placements']:
                    link = f'[{name}](skills/{name}/README.md)' if markdown else name
                    print(f'- {link} — {item["title"]} ({item["status"]})')
            print()


def select(catalog, args, agents, confirm):
    def allowed(item):
        return item['status'] == 'approved' or args.include_experimental

    roots = args.names or [
        name for name, item in catalog.items() if allowed(item) and
        (args.all or any(p['stage'] == args.stage for p in item['placements']))
    ]
    if not roots:
        raise ValueError('No eligible skills in this selection. See --list.')
    selected = {}
    offered = set()

    def visit(name, reason):
        if name in selected:
            return
        if name not in catalog:
            raise ValueError(f'Unknown skill: {name}. See --list.')
        item = catalog[name]
        if not allowed(item):
            raise ValueError(f'{name} is experimental ({reason}). Use --include-experimental.')
        unsupported = set(agents) - set(item['agents'])
        if unsupported:
            raise ValueError(f'{name} unsupported for {sorted(unsupported)} ({reason})')
        for child in item['dependencies']['required']:
            visit(child, 'required by ' + name)
        selected[name] = reason
        for child in item['dependencies']['optional']:
            if child in offered or child in selected or child in roots:
                continue
            offered.add(child)
            if not allowed(catalog[child]) or not set(agents) <= set(catalog[child]['agents']):
                print(f'Skipping optional {child}: experimental or unsupported')
            elif args.yes or args.dry_run:
                print(f'Optional for {name}: {child} (skipped, select by name to include)')
            elif confirm(f'Include optional {child} for {name}?'):
                visit(child, 'optional for ' + name)

    for name in roots:
        visit(name, 'selected')
    return selected
