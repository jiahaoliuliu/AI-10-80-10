# Private handoff

Return a concise report proportional to the request. Include these fields where relevant.

1. **Target and scope** — mode, request URL or patch fingerprint, repositories, source and target refs and IDs, merge base, parent snapshot, draft status, freshness and evidence origin.
2. **Coverage** — path counts by reviewed, pending and inaccessible status, important files, affected modules, consumers and platforms. For large changes include batch boundaries, next path or page and reasons for gaps. Keep the ledger in the response or caller context. Do not write notes automatically.
3. **Findings** — impact, confidence, triggering conditions, expected and actual behavior, revision, path, side and line where available, supporting observation and narrow remedy. Label remote-head, local-only, CI and inferred evidence separately. Use a provider-supported commit permalink or commit plus exact path and line. Avoid local line annotations when the workspace differs.
4. **Existing feedback** — unresolved threads and counts where known, technical status, grouped duplicates, general comments and formal decisions. State what could not be read.
5. **Checks and workspace** — inspected CI and tested IDs, checks actually run, checks proposed, worktree use, any retained artifacts and local state preserved.
6. **Outcome** — complete for the declared scope, partial with reason, or blocked with the minimum next action. Give reviewers the remaining decisions. Never equate completed inspection with approval.

On resume compare the host identity, base, head, merge base, parent and local snapshot to the previous evidence. Reuse unchanged coverage only after checking dependencies and scope. If material changes occurred, reopen affected paths. Omit private logs, credentials, personal details and unrelated working files.
