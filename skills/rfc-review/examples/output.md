# Review v1

**F1 · P1 · Stale availability on Back.** Section §1 reuses rows without updates. If a place closes during the details visit, it remains visible under Open now. This violates AC2 and the module guide. Keep the selection but reload availability. To close F1, change one of two open places to closed during the visit and verify that only the still-open place returns.

| Criterion | Evidence | Status | Check |
| --- | --- | --- | --- |
| AC1 | §1 | Covered | Press Back and verify Open now stays selected |
| AC2 | §1, §3 | Conflicting | Change availability between requests and check both rows |
| AC3 | §2 | Covered | Submit a new query and verify selection clears |

**Not ready.** Keep the return path in draft pending F1. Retain the reset rule in §2. Review scope covers the supplied proposal and guide excerpt. No live system was inspected.

# Review v2

**F1 closed at design review.** Revised §1 refreshes availability with the existing selection. Revised §3 exercises the counterexample. No new blockers found in the supplied scope.

| Criterion | Evidence | Status | Check |
| --- | --- | --- | --- |
| AC1 | §1 | Covered | Keep the selection after reload |
| AC2 | §1, §3 | Covered | Remove only the newly closed place |
| AC3 | §2 | Covered | Clear the selection on a new query |

**Ready.** Carry all three checks into planning. Watch for the existing reset on refresh in the model. Separate that behavior from new-query reset. No material evidence gaps remain for this review. Execution, test results and developer approval are pending.
