# Recovery policy

The caller owns one recovery ledger. Return one next action per incident. Never create a second budget or dispatch a second remedy for the same work. Preserve original failures, stable incident identifiers, hypotheses, actions, results and any operation in flight across handoffs, revisions and resumes. Reconcile uncertain outcomes before proposing another attempt. Unknown history after interruption blocks automatic recovery.

| Finding | Route |
| --- | --- |
| Confirmed scoped production, build or dependency defect | Step 4 with the specific correction, then Step 5 regression and affected checks |
| Confirmed incorrect test, fixture, missing case or coverage gap | Step 5 with the exact behavioral contract and appropriate test generator |
| Suspected unstable test | Step 5 for controlled reproduction before deciding between product and test repair |
| Confirmed transient infrastructure incident | Return `transient_infrastructure` to the monitor |
| Confirmed orphaned running job with replacement capacity | Return `confirmed_stall` to the monitor |
| Verified source and target integration gate | Return `conflict` to the monitor for guarded evaluation |
| Configuration, permissions, environment, external or pre-existing failure | Identify the owner and narrowest remedy. Correct only when confirmed and in scope |
| Inconclusive or disputed behavior | Return the next discriminating experiment or the specific decision needed |

Automatic recovery requires current evidence, confirmed cause, applicable scope, authorization and available budget. High confidence alone supports a targeted investigation, not speculative edits. Never label an intentional cancellation, superseded run, pending approval, ordinary queue or slow execution as a recoverable failure.

During active watches the monitor owns reruns, isolated job replacements and guarded conflict recovery. Honor its effective settings and opt-outs. Default to two infrastructure attempts shared by retries and replacements per incident (configurable from zero to three), one rebase attempt per watch and at most three unsuccessful corrections per failure. Never emit a permission or safety flag merely from a diagnosis. Never expand a job retry to the whole pipeline. If the monitor is unavailable, return the proposed operation to the authorized owner without performing it. No rebase or history change by triage.

In recovery mode, coordinate automatic in-scope corrections through `structured-implementation` and `structured-testing` when available. With a caller, return the handoff so only one workflow executes the correction. Otherwise use the same scoped steps where authorized. Require a materially different hypothesis before each further attempt. Preserve tests and validation gates. Never delete or disable a failing test, weaken assertions, change expectations without contract evidence, add arbitrary delays or retries, lower coverage, disable rules or exclude modules to obtain a pass.

Validate the smallest regression and then run applicable final checks. Return verified changes to the caller for authorized delivery through `update-existing-pr` and renewed monitoring of the new head. Report local success separately from observed CI success. Stop on changed scope, exhausted budget, missing evidence or an unresolved approval.
