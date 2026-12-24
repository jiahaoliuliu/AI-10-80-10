# Example input

## Fictional Git history

The remote default points to `origin/main`. The current branch is `experiment`. Treat the following as the entire local snapshot in UTC.

| Date | Ref | Hash | Author | Diff |
| --- | --- | --- | --- | --- |
| May 1 | origin/main | 17aa001 | Alex | Add a search screen |
| May 4 | origin/main | 17aa002 | Casey | Clear filters in SearchModel.refresh before loading |
| May 5 | origin/main | 17aa003 | renovate[bot] | Automated dependency bump only |
| May 6 | origin/main | 17aa004 | Sam | Whitespace-only formatting |
| May 7 | origin/main | 17aa005 | Lucia | Add search tests to CI in ci.yml |
| May 7 | experiment only | 17aa006 | Alex | Prototype a filter fix |

## Conversation

> Loop me in on recent updates.

Choose **5** when prompted. Supply **2026-05-04** and **2026-05-07** as the inclusive dates. Assume no GitHub connection.
