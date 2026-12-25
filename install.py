"""Install skills from this checkout using only the Python standard library."""
import argparse
import sys

sys.dont_write_bytecode = True

from installer import agents, catalog, installation


def confirm(question):
    return input(question + ' [y/N] ').strip().lower() in ('y', 'yes')


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('names', nargs='*', help='one or more catalog names')
    parser.add_argument('--stage', choices=catalog.STAGES)
    parser.add_argument('--all', action='store_true', help='select all eligible skills')
    parser.add_argument('--list', action='store_true', help='show the catalog')
    parser.add_argument('--markdown', action='store_true', help='show the catalog as Markdown')
    parser.add_argument('--agent', choices=(*catalog.AGENTS, 'all'), help='all means all detected agents')
    parser.add_argument('--local', action='store_true', help='use the current project directory')
    parser.add_argument('--dry-run', action='store_true', help='preview without writing')
    parser.add_argument('--yes', action='store_true', help='skip prompts and keep modified copies')
    parser.add_argument('--force', action='store_true', help='back up and replace modified copies')
    parser.add_argument('--include-experimental', action='store_true')
    args = parser.parse_args()
    listing = args.list or args.markdown
    if sum([bool(args.names), bool(args.stage), args.all, listing]) != 1:
        parser.error('Choose skill names, --stage, --all or --list.')
    try:
        entries = catalog.load()
        if listing:
            return catalog.listing(entries, args.markdown)
        clients = agents.choose(args)
        selected = catalog.select(entries, args, clients, confirm)
        jobs = installation.plan(entries, selected, clients, args.local)
        installation.run(entries, jobs, args, confirm)
    except EOFError:
        parser.error('No answer received. Use --agent and --yes for unattended installation.')
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
