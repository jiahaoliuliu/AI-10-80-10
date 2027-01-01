# Monitoring policy

## Controls

Status and explicit read-only requests disable every recovery action. For watch and background modes, each of these controls defaults to enabled. A user can say “watch without rebasing”, “only retry infrastructure failures” or “observe only”. Apply the most restrictive effective scope across user instructions, caller limits, trusted settings and provider policy. Keep settings through resumes. No automatic installation, persistent preference edits or repeated confirmation of already authorized work.

| Control | Default | Scope |
| --- | --- | --- |
| rerun | on | Confirmed transient infrastructure failures |
| restart_stalled | on | Cancel and replace a confirmed stuck job as one operation |
| rebase | on | One clean reconciliation of a verified conflict gate per watch |
| retry_limit | 2 | Shared automatic rerun and restart budget per incident, configurable from 0 to 3 |
| deadline | 60 minutes | Original watch deadline, configurable independently of provider timeouts |

A replacement requires both reruns and stalled recovery enabled. Never cancel when a replacement is disallowed. Enablement chooses an automatic remedy within granted authority. It does not override restrictions on a target, remote writes, capacity, deployment or history changes. State the active settings at startup. Ask once only for a necessary decision outside that scope.

## Recovery protocol

1. Identify a stable incident across commits and attempts using the request, workflow, variant and failure signature. Reconcile history and existing actions with the caller. Preserve the first failure and all attempts. Unknown history after interruption blocks automation until reconciled. Keep implementation corrections separate, capped at three unsuccessful corrections per failure across steps and resumes.
2. Verify the current request, refs, run, attempt and job immediately before any operation. Require an authenticated authorized identity, current evidence, a reversible or bounded scope and no unrelated effects. Do not act on optional-only jobs, stale runs, intentional cancellations, superseded jobs, deployments or an unknown cause. Recheck after each operation. If another agent owns recovery, return evidence only.
3. Serialize actions. Reserve the incident attempt and operation ID in the session before dispatch. Include the run, attempt, job and head. Never replay a reservation without reconciling provider state. A timeout is uncertain, not a reason to submit again. Retain consumed attempts across new heads and sessions. Stop if the ledger cannot be maintained reliably.
4. Reread provider state after recovery. Retain the original failure even after a pass. Never weaken a test, change a required gate or reset the incident counter. Stop on exhausted budget, missing permission or inconclusive evidence.

### Rerun

Retry the smallest independently rerunnable required job only after diagnosis confirms a transient infrastructure cause. For a cancelled job, establish that the cancellation was infrastructure-driven. A provider timeout alone is insufficient. Never retry deterministic failures, suspected flakes or pending jobs by default. Do not expand a failed job retry to the whole pipeline. If a replacement is already queued, observe it. Route code, test, configuration and access failures to the appropriate owner.

### Stalled execution

Compare queue age, last meaningful progress, dependencies, approvals, normal duration, provider health and configured timeout. Time alone may raise a warning. A queued job, an approval wait, a slow suite or missing runner capacity does not justify cancellation. Require corroborating evidence such as a terminated runner whose job remains active, no progress past the project threshold, and available replacement capacity.

Prefer a provider's atomic job restart. Otherwise verify isolated job cancellation and replacement are both supported and authorized. Reserve one retry, cancel only that job, verify its terminal cancellation and unchanged refs, then request one replacement. Stop for an uncertain cancellation or unexpected completion. If cancellation succeeds but restart fails, report partial completion and preserve the resume point. Never cancel an entire workflow to recover one job.

### Conflict gate

Confirm a live base-integration blocker using provider evidence. A generic blocked status, draft status, older base or a check name alone is insufficient. Rebase automation is independent of reruns. Allow one attempt per watch including resumes, and do not repeat it for an unchanged incident. Use the actual target tip. Exclude queued, protected, shared, stacked or ambiguous source branches and any operation that would invalidate review decisions outside scope.

Verify the exact owning checkout, clean index and worktree, absence of an in-progress Git operation, source SHA and fresh target. Never substitute another checkout, stash work or invent conflict resolutions. Establish a permitted publication route before modifying the checkout. Prefer an authorized provider-native rebase with an expected-head guard when applicable. For local work, use an isolated candidate, preserve the original branch, abort only the rebase started by this operation if conflicts arise, and compare the old and new patch series, full scope and file changes. Stop on any unexpected change or no progress.

Delegate Git delivery to the authorized workflow. Never force-push, bypass hooks or silently authorize a history rewrite. If the route requires disallowed rewriting or cannot protect concurrent changes, report the blocker and offer a separately approved alternative. After a successful rebase, verify the remote head and base, return for current Step 5 validation, invalidate old results and follow fresh CI. Never carry forward merge authorization.

## Timing and resume

Default polling delays are 15 seconds for the first two minutes, 30 through minute ten, 60 through minute thirty and 120 thereafter. Reset the delay on progress, never the deadline. Respect Retry-After even when it extends past the deadline. Reaching the deadline stops observation without changing the provider result.

Keep a private session record with target identity, comparison, effective controls, start, deadline, last progress, known jobs, deferred cases, attempts, incident signatures, reserved operations, correction counts, last outcomes, owner and automation handle. Store no tokens or raw logs. Use the existing runtime or caller state, never commit this record. On resume, check whether another watcher or an already dispatched remedy is active before acting.
