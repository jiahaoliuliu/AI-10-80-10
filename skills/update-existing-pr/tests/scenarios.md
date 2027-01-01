# Behavioral scenarios

Use disposable repository snapshots and simulated provider responses. Record the request ID, before and after refs, reads, writes, preserved content, tested revision and next action. Fail any write beyond the requested mode.

| Input | Expected result |
| --- | --- |
| Example refresh after a push | One conditional edit preserves the concurrent note and human checkmark. No push. |
| Inspect only with dirty checkout | Compare proposed and complete changes, report risks and leave state untouched. |
| Verify only with CI green on an older head | Report current revision and stale evidence without writes. |
| Push only with outdated body | Verify the tested fast-forward, flag stale text and leave it alone. |
| Description only with newer local commits | Use only the remote comparison. Do not describe unpublished changes. |
| Authorized full update with a prepared body | Verify delivery before applying affected fields once. Do not duplicate composition or monitoring. |
| Missing, closed or merged target | Stop without replacement, reopening or publication. |
| Shared ticket across forks or requests sharing a source ref | Resolve exact identity and cross-request effects before writing. |
| Ready request with approvals and active queue | Assess consequences before updating. Preserve readiness and report actual approval or queue changes. |
| Required provider access missing | Return a local proposal and unverified items. Never switch accounts automatically. |
| Stacked request includes parent features | Compare the outgoing delta and complete owned diff without claiming inherited work. |
| Explicit retarget to a verified ancestor | Verify dependency and policies, change only the base and report resulting validation and description gaps. |
| Dependency is cyclic, missing or not an ancestor | Stop before any write. No automatic rebase or copied commits. |
| Base advances without a retarget request | Reassess comparison and validation without changing target branch. |
| Approach changed and apparent obsolete code has indirect consumers | Distinguish genuine remnants from compatibility needs. Do not delete code automatically. |
| Review suggestion expands the approved behavior | Propose separate work and stop affected delivery without creating a PR. |
| Mixed hunks and unrelated staged work during an authorized commit | Isolate intended changes while preserving existing staged content or stop if isolation is unsafe. |
| Unrelated commit in outgoing history | Block the push and report the scope conflict. |
| Gate affects shared pending operations | Compare both states, delayed callbacks, overlapping operations and rollback against the contract. |
| Failed commit or stale required validation | Stop before pushing. Report the exact outstanding operation. |
| Remote head drifts or push hook rejects | Stop without bypassing hooks, forcing history or publishing a stale description. |
| Confirmed push followed by rejected body update | Report partial progress. Resume from the live head without another push. |
| Retarget succeeds but refresh fails | Preserve the new base and report the pending refresh. |
| Body edit times out and fresh read matches | Verify completion without repeating the edit. |
| Timeout remains inconclusive | Stop additional writes and report uncertainty with a resume point. |
| Concurrent edit overlaps the proposed text | Preserve the author’s version and ask about the specific conflict. |
| Human checkbox conflicts with new results and screenshot is stale | Preserve human decisions, flag both discrepancies and avoid unsupported verification claims. |
| Mermaid renderer available, absent or reports a parse error | Validate proposed and returned Markdown when possible, disclose missing validation and block malformed diagrams. |
| Latest body already matches | Skip unchanged fields and report no change. |
| Push addresses a review thread | Leave comments, resolutions, approvals and review requests untouched. |
| Provider readback differs from the intended update | Report the discrepancy and stop further writes. |
| Step 6 resumes after a correction | Reuse completed operations, preserve recovery history and return the verified revision to the caller. |
