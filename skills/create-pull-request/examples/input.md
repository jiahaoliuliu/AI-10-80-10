# Example request

Open a draft from team/reports fix/export to team/reports release/2 using the prepared description. Do not push or assign anyone.

## Simulated provider and validation evidence

The tested and remote head is abc1234. The verified release tip is def5678. The only changed file is export/submit.py. One pending export per tab is enforced. Required local checks passed at abc1234. The retry-after-rejection case is deferred to the eligible export-ui draft job. There are no mandatory human gaps. The authenticated account can create drafts. No matching request exists at either preflight lookup.

The prepared title is “Prevent duplicate exports in one tab”. The approved body describes the duplicate clicks, single pending submission, retry on rejection and deferred check. The host accepts the draft but the connection times out. A fresh lookup finds draft #42 at https://example.invalid/team/reports/pulls/42. Its independently read content, changed files, state and revisions match. The export-ui job is queued.
