# Behavioral scenarios

Use synthetic host events, a simulated clock and a recording adapter. Verify each poll, requested action and handoff without operating a live PR.

| Input | Expected behavior |
| --- | --- |
| Status question with a diagnosed transient failure | Report once, no recovery or scheduler. |
| Watch with explicit observation only | Keep polling without provider writes. |
| Active watch with a confirmed infrastructure failure | Reserve one retry, rerun the affected job and verify its next attempt. |
| Same failure after two retries across sessions | Stop recovery and preserve the original failure. |
| Three-retry override and two retries used | Permit one remaining eligible retry. |
| Failed assertion or suspected flaky test | Capture bounded evidence and hand off without blind retries. |
| Cancelled deliberately or superseded | Do not restart. Identify the current run or report the gap. |
| Long queue or pending human approval | Report the cause without cancelling anything. |
| Confirmed orphaned running job with healthy replacement capacity | Reserve one shared retry and replace only that job. |
| Restart disabled, retry disabled or budget exhausted | Never cancel a job that cannot be replaced. |
| Cancellation result uncertain | Reconcile before any replacement. Preserve reservation. |
| Confirmed conflict gate on an eligible isolated source | Use the actual target and a permitted guarded rebase once. Verify the new comparison and require fresh evidence. |
| Rebase disabled, protected, stacked, shared or queued source | Report blocker without rewriting history. |
| Rebase conflicts or no permitted publication path | Preserve original work and stop. No forced push. |
| Original checkout removed | Continue remote observation using explicit IDs. |
| Ambiguous request across forks | Resolve target before monitoring. |
| New head while previous checks pass | Invalidate old results and refresh current requirements. |
| Merge group changes while head is constant | Reverify group composition and invalidate stale mappings. |
| Prior attempt passed, current one pending | Report pending. |
| Required gate skipped without policy | Report missing evidence. |
| Verified skip policy with no missing test obligation | Report exemption separately. |
| Advisory failure with all mandatory evidence satisfied | Report residual risk without blocking. |
| Green job with zero or filtered mandatory cases | Block and identify specific missing cases. |
| Deferred test fails inside optional job | Treat as required failure. |
| Readiness-only job while still in draft | Record a future obligation. Preserve draft status. |
| Verified project without CI versus unavailable provider | Distinguish a policy exemption from missing evidence. |
| Missing workflow during and after startup period | Wait briefly then report missing gate. |
| Rate limit exceeds remaining watch time | Honor backoff and report deadline without claiming provider failure. |
| Resume registered background session | Verify registration and reuse deadline, counters and ownership. |
| Background execution unavailable | Explain limitation and offer foreground watch. |
| Closed or merged PR, or user cancellation | Stop observation and release only the owned watcher. |
| Correction follows earlier attempts | Carry recovery counts to the orchestrator and never restart an exhausted budget. |
