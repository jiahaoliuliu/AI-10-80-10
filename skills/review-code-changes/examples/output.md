# Favorites review result

## #1 — Rejected saves remain visible in Favorites

**Major · High confidence · Regression · H, favorites/save lines 2–4**

Start with an absent item and a quota rejection. At B the store remained unchanged. H persists the item before the service responds. The error reaches the caller, but neither layer restores the list. Both views show the rejected item, violating the rejection requirement.

**Proposed correction.** Restore the previous write order if immediate display is unnecessary. If optimistic display is required, restore the previous membership on definitive rejection. Confirm that interaction choice before changing timing. Correction risk is moderate because two views share state.

**Suggested regression check**

- **Arrange** an absent item and a service that rejects the save.
- **Act** by saving once.
- **Assert** that the rejection reaches the caller and both views still exclude the item.

Keep the successful-save case as a control.

**Partial review.** One confirmed defect from the supplied comparison and caller contracts. The full diff and execution results were unavailable. No tests were run. The caller owns correction and validation.
