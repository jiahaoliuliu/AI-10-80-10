# Operating rules

## Watch and recovery

- Prefer authorized provider events with periodic reconciliation. Otherwise poll every five minutes for four hours by default. Honor explicit overrides, provider limits and cancellation. Record an absolute deadline with time zone. Share the watch and deadline with CI monitoring. Do not start overlapping watchers or renew the budget on resume.
- Use current authenticated CLI, API or connector reads. Fetch all pages of comments, inline threads and replies, review bodies, review decisions, general discussion, bot messages, checks and policy. Include resolved and outdated items. Reconcile edits, withdrawn reviews, reopened threads and new commits even when timestamps or counts appear unchanged.
- At baseline show each item with stable ID, author, type, link, revision, thread status and original text with line breaks, redacted as needed. On subsequent checks show deltas only, including changed assessments and newly relevant old comments. Notify once per distinct event. For long lists provide a private detailed ledger and a short decision summary.
- Without persistent execution, give a snapshot and say the watch is inactive. On missing access, give a manual checklist covering target and revision, change history, unresolved discussions, current required approvals, CI/CD job results and conflicts. Label unverifiable facts. Do not assert readiness from local state.
- Stop on verified readiness, closure, external merge, cancellation, deadline, return to draft or loss of essential access. Preserve progress and disclose any pending jobs. Stop dependent actions if a decision is missing, but keep independent observation running within the original window when possible.

## Feedback assessment

For each item compare the exact claim and proposed remedy separately. Read the referenced revision and latest code, call sites, regression tests, conventions, ticket, plan and earlier decisions. Check related changes and real contracts when relevant. Reproduce safely where possible. Do not assume a test fixture proves a production contract. A changed line alone does not make a concern obsolete.

- Type — defect, testing, improvement, architecture, question, suggestion or informational.
- Assessment — valid, partially valid, incorrect, already addressed, outdated, duplicate, out of scope or inconclusive. Record the related ID for duplicates. Identify missing evidence instead of guessing.
- Report — ID, original comment, evidence with paths or links, user impact, risk, proposed action, test plan and developer decision needed. Preserve reasoned dissent. Neither a bot nor a human gets automatic precedence.
- Keep a stable batch mapping. For example, “fix 1 and 3, explain 2, defer 4” authorizes only the described corrections for 1 and 3 and a private explanation for 2. Recheck overlaps before editing. A change to an approved approach or premise reopens only affected decisions. Never roll a pending correction into an automatic conflict fix.

## Conflicts and CI

Detect conflicts against the actual target, including develop when applicable. Distinguish unknown mergeability from confirmed conflicts. For each new or materially changed conflict notify the developer before action with request, target, files, known cause or uncertainty, impact, risk, mode and proposed next step.

- Resolve preference in order — explicit developer instruction, PR, repository, global, automatic. Read-only and explicit scope restrictions prevail. In approval-required mode show the proposed resolution and wait for approval of the specific files and revisions. In automatic full mode use `resolve-pr-conflicts` if available, or follow these rules.
- Verify source and target tips against the host. Protect work in progress using an isolated clean workspace. Follow repository conventions. Automatic examples include compatible imports, independent additions and unaffected fixtures only when both intentions are demonstrably preserved. Stop for competing business behavior, data migrations, security-sensitive changes, architecture choices, unclear ownership or possible lost work. Never pick an entire side blindly. Rebase, history rewrite or force-push requires separate explicit authority.
- Check the combined diff, conflict markers and tests for both changes. Commit separately, push only if authorized and verify the resulting revision. Report outcomes and follow the same revision checks as corrections. Stop on a moving target or unresolved risk and reassess.
- Use `monitor-pr-ci` and `diagnose-ci-failure` when available. Report required failures immediately. Retry only verified transient infrastructure failures in authorized full mode, two retries per incident by default, configurable from zero to three. Record consumed attempts across watchers and restarts. Never retry a product assertion to make it green. Investigate test or product failures and present corrections for approval. Escalate exhaustion, uncertain causes and unrelated failures.
- Check policy, provider status, trigger, exact revision and required test execution, including the parents of synthetic merge builds. Distinguish advisory results from mandatory failures. Always refresh after new commits.

## Validation and revisions

Use existing procedures for Steps 4–8 if available. Preserve approvals and constraints specific to Step 9 when calling helpers.

1. Implement only the agreed correction with `structured-implementation`. Use existing specialists where relevant. Check the full diff for unintended changes.
2. With `structured-testing`, reproduce defects, add focused regression coverage, run affected suites and verify acceptance criteria. Prefer automation. Record remaining manual gaps and failures without claiming a pass.
3. Commit incrementally and push approved changes when authorized. Verify the remote tip. Use `structured-pull-request` for the same existing PR and recheck CI/CD. Never open another PR. Refresh stale descriptions or visual evidence only with permission using `update-existing-pr` or `manage-pr-visual-evidence`.
4. On any new base, head, target or stack, including another author's push, invalidate affected evidence. Reassess through `structured-review` and obtain developer sign-off for the new comparison. Verify retained or dismissed reviews under live policy, unresolved change requests, conflicts and CI/CD. Recheck approval obligations with `review-code-ownership` and reconcile Step 8 through `structured-review-request` when necessary. Do not re-invite automatically.
5. Reevaluate open and previously handled feedback, approved plans, pending replies and affected technical constraints. Keep unaffected decisions. If a new reply, edit or revision changes the substance or destination of approved text, stop and seek approval for a fresh draft. Read back uncertain writes before any retry.

## Checkpoints and notes

Keep a private, sanitized checkpoint in the session or an approved durable location. Include repository, PR, base/head and target, event cursor and IDs, assessments, accepted constraints, correction and commit mapping, permissions and outstanding decisions, draft versions, verified reply IDs, conversation states, conflicts, checks, incident budgets, reviewer decisions, note reference, deadline and monitor handle. Never persist credentials or private review text in the repository. When resuming, verify current state and reconcile each prior action before continuing. If exact approved text cannot be recovered, preview again.

In full mode, reuse the existing task note when authorized. Enabled means update automatically, disabled means skip silently, unset means ask once without delaying monitoring. Earlier one-time permission for a plan or implementation note does not extend to feedback. Record significant findings, decisions, rationale, corrections, evidence and review status under Review feedback. Refresh the implementation summary if appropriate within permission. Preserve the plan, human edits and prior decisions. Update by request and feedback ID, verify the result and avoid raw conversations. If unavailable or ambiguous, offer a copyable summary without creating a page or blocking Step 10.
