# Stack safety

## Identity and recovery

1. Use authorized provider reads. Follow all pages of branch and request listings, including drafts, recently closed and merged candidates. Inspect source and target repository IDs, refs, revisions, dependency links, feedback IDs and scope. Trace ancestors and descendants. Reject self-dependencies and cycles. A shared ticket, title or branch name alone cannot identify a child.
2. Reuse a verified matching branch or draft. Do not overwrite an occupied name. Distinguish other valid children from duplicates. If there are multiple matches, a ready child, a closed request, incomplete visibility or an unexpected target, pause affected writes for clarification. Verify whether merged work already satisfies the request. Never reopen or change a child automatically.
3. Recheck before branch creation, push and publication. If the parent advances, suspend affected delivery, compare revisions and renew stale checks. Reuse unaffected decisions. If assumptions or scope change, seek renewed approval. Stop on conflicts or lost access. When the parent closes or merges during work, preserve the child and hand off reconciliation. Do not silently convert the work into a standalone PR.
4. Save a private sanitized checkpoint outside tracked files. On interruption, reconcile actual branches, commits, checks and provider state before resuming. After a timeout, look up the exact branch or draft. Verify an existing result once. If absence or success cannot be established, report unknown and hold retries. Never force-push or duplicate uncertain work.

## Handoff

Record feedback IDs, decisions, parent URL, original target, parent source and pinned tip, child URL or unpublished status, child branch and tip, comparison, merge order, tests, CI and unresolved blockers. Include other known children and branch retention risks. Redact private data. A proposed branch or unverified draft is never a published link.

For Step 9, keep the parent review active. Return evidence for private reply drafts only. Each public reply needs exact developer approval. A required change request, unresolved blocker, missing approval or non-green mandatory check still blocks the parent.

For Step 10, pass these obligations forward without executing them here:

- Before parent merge, rediscover dependents and record their refs and comparisons. Check automatic source deletion and retarget behavior. If a dependent could lose its base, hold cleanup and flag the risk before merge until a safe preservation plan is confirmed.
- Verify the parent actually merged and inspect each child's live target. If necessary and authorized, retarget to the verified integration branch. Account for nested stacks and preserve remaining dependency order.
- After squash, rebase or other history changes, compare the intended child patch to the resulting diff. Escalate duplicated parent changes or required history repair. Recheck conflicts, required tests, CI and review evidence. Keep drafts in draft state. Do not delete the parent branch while dependents still need it or their state is unknown.
