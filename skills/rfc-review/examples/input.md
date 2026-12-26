# DEMO-42 · Review the return path

Use only this fictional evidence. The proposal is pasted in full. There are no diagrams, comments, unresolved approvals or external documents.

## Agreed outcomes

- AC1 — Back keeps “Open now” selected.
- AC2 — A place that closes while details are open disappears on return.
- AC3 — A new search clears the selection.

The module guide requires fresh availability on return. The model currently clears filters on every refresh. Its test fixture can change availability between requests.

## Proposal v1

- §1 Return — On Back, reuse the selected filter and cached rows. Skip the availability request. No background updates occur.
- §2 New search — Clear filters before loading a new query.
- §3 Verification — Search maintainers will test selection on Back and reset on a new query before release. If either fails, revert the change.

> Review v1 against DEMO-42 and hand the verdict to the planner.

## Second turn

Replace §1 with “On Back, preserve the current selection and reload availability with that selection before showing results.” Extend §3 to test a closing place alongside one still open and revert on stale results. All other sections remain unchanged.

> Reassess v2 against the same criteria. Did the original blocker close?
