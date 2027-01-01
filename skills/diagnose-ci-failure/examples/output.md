# Draft 42 · Duplicate save after reopening

The integration job recorded two requests for one item instead of one. Packaging was cancelled because integration failed. It needs no separate correction.

**Likely production defect · PR-introduced · High confidence**

Run 101, attempt 1 tested h2 against b1. Favorites.reopen passed on b1. The trace shows the reopened screen submitting again while the first save is pending. The change to screen-local state could explain why the new screen no longer sees that operation.

**Next check** — Hold the first response in an isolated test, reopen the screen and verify the number of submissions before releasing it. Compare the same sequence on b1. If confirmed, return the state ownership correction to Step 4 and rerun the regression and affected integration suite in Step 5.

No reproduction, edits or retries were performed. The incident has used zero of two default infrastructure retries and zero of three correction attempts.
