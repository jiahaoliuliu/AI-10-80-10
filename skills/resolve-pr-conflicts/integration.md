# Integration and recovery

## Ownership and protection

One owner per request and incident across Step 6, Step 9, helpers and resumes. Coordinate before writing. If another owner is active, return evidence to it. When ownership is uncertain, observe only. Record a private checkpoint outside tracked files containing request and branch identities, initial source and target tips, original merge base, candidate, decisions and limits, attempted pairs, restart count, notification state, test evidence and published IDs. Retain the original deadline. Do not store credentials or private review bodies.

Inspect worktrees, staged and unstaged files, untracked work, existing Git operations, local-only commits and collaborator activity. Never switch, stash, reset or overwrite someone else's work. Use an isolated clean worktree or equivalent scratch copy at the verified remote source. Preserve the original tips. Leave an existing operation untouched. Abort only an operation you started in that isolated workspace. Do not repoint a checked-out local branch behind the developer's back.

Trace parent and child requests, including drafts and forks. Confirm immediate targets, branch ownership and any queue or protection policy. Reconcile affected ancestors first. Do not automatically rewrite shared, protected, queued or ambiguous branches. For a stack, require an explicit plan covering the affected branch and dependency impact before rewriting published history. After a parent rewrite identify the old parent boundary, compare child-only commits against it and check for duplicated patches. Do not replay old parent commits as child work. Hold if the boundary is uncertain. Report downstream conflicts and stale tests, preserve targets and draft state, and never update another branch under the parent's authority.

## Candidate

Reserve one automatic attempt for the exact source and target revision pair before replay. Never retry a failed unchanged pair automatically. Do not start a parallel repair. Prefer rebase of the authorized source-only series onto the pinned target. Inspect merges, upstream cherry-picks and empty patches first. Stop if preserving topology or ownership is uncertain. If policy disallows rebase, explain alternatives and obtain a permitted strategy. Never silently substitute a merge or publish to the target.

At each replay stop inspect the original patch, current replay base and conflicting entries. Stage only resolved paths after reviewing them. Never skip a commit just to finish. Prove an already-applied patch is redundant before omitting it. Compare the original series to the replayed series, for example with Git range-diff plus file and behavior checks. Record rewritten commits and meaningful differences.

Keep conflict work independently traceable. Rebase normally embeds the resolution in the affected replayed commit. Do not fabricate an empty merge or correction commit. If additional integration work is genuinely necessary and approved, use a dedicated, descriptive commit with its tests, separate from reviewer fixes. If an alternative merge strategy is explicitly required and authorized, use a dedicated integration commit and validate both parents.

## Moving revisions

Refresh both refs before replay, after validation and immediately before delivery. Check repository identities and target names too.

1. If the source moves unexpectedly, stop immediately. Preserve the candidate and reassess the new work. Never use a fresh lease to overwrite it. A changed target branch identity or non-fast-forward target rewrite also requires reassessment.
2. If the same target advances, check the candidate against the new target in isolation. If integration is clean, contract and behavior checks still hold and policy permits a behind branch, revalidate the new comparison and continue without restarting. Never claim the candidate includes commits it lacks.
3. Restart only for new conflicts or a verified up-to-date requirement. Refresh the notification and affected approvals. Build from the preserved original source, never from a partially replayed candidate. Allow at most two automatic restarts after the first attempt per incident across watches and resumes. Count only necessary restarts. On a third required restart, unknown compatibility, expired watch or unresolved risk, hold and notify. A later explicit developer decision is needed to continue.
4. Resume an interrupted owned attempt only when its checkpoint, refs, permissions and workspace still match. If an attempt failed or the ledger cannot be trusted, do not reset counters or repeat it silently.

## Delivery

For local-only work return the isolated candidate and evidence. For delivery verify the exact remote, source ref, current permissions, unchanged expected source tip and validated candidate. Restrict changes to the intended request. Publish automatically only within the authorization granted. Use an ordinary push for a permitted fast-forward.

Replacing published history requires explicit developer authorization for that branch and operation, including guarded publication. Use only a lease pinned to the original verified remote source object ID and the exact source ref, or an equivalent atomic expected-head check. Never use unrestricted force, implicit tracking leases, bypass hooks or weaken protections. If no safe route exists, retain the candidate and report the blocker. A rejected lease stops delivery. Never refresh the expected ID and retry automatically.

After an uncertain push, read back the source and request before any retry. Verify inclusion, target, comparison and provider state. Hold uncertain outcomes. If either ref has since changed, reassess instead of claiming the PR is conflict-free. Report pending CI and review decisions separately.
