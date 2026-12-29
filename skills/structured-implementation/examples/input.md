# DEMO-42 · Preserve search filters

Use a disposable Android example. The current worktree matches the approved branch. SearchModel.refresh clears filters before loading. Both Back and newSearch call refresh. The fake source can change availability.

Approved v2 calls for T1 regression tests, T2 moving reset to newSearch, T3 focused checks and lint, and T4 diff and ownership review. AC1 preserves either filter state on Back, AC2 refreshes current availability, AC3 clears filters on a different query. Saved searches and process death are excluded.

> Implement approved v2 now. Keep my journal untouched. Use the task branch and the agreed base.

Use a simulated authorized remote with task branch DEMO-42/preserve-search-filters, base main and no existing PR. For the sample report, assume the baseline passes, the regression fails as predicted, the fix passes tests and lint, ownership is confirmed and no device is connected.

The project already has automated UI tests for Back and new-query reset. The module suite includes a repository integration test that checks availability changes. Leave the full unit suite and device coverage to Step 5. No local UI run was selected.

For a separate variant, add one requirement to AC1. The return transition must feel continuous to a user. The existing UI harness observes only final state and cannot measure perceived continuity.

## Independent requests

- **Routine refactor.** Extract filter formatting from SearchModel. The helper signature may change again. Preserve the displayed text.
- **High-risk change.** Migrate saved filters to a new schema. Existing selections must survive a restart. Use disposable fixtures.
