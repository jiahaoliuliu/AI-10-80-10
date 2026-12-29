# DEMO-42 v2 · Ready for Step 5

Simulated Android worktree on `DEMO-42/preserve-search-filters`, based on `main`. T1–T4 are complete. No scope changes. Search owns both changed files.

- `abc1234` — Preserve filters on Back and reset them only on a new search. Pushed and verified at the task branch tip.
- T1 and T2 form one commit. The new regression failed before the fix because refresh cleared the selection. Only newSearch now resets filters in `app/SearchModel.kt`. The test lives in `app/SearchModelTest.kt`.
- T3 and T4 needed no further edits. On the local debug build at `abc1234`, `./gradlew :app:testDebugUnitTest --tests '*SearchModelTest' :app:lintDebug` passed. The baseline was green.

| Criterion | Implementation | Focused evidence | Step 5 |
| --- | --- | --- | --- |
| AC1 | T2 preserves filters on Back | Both selection states passed | Run the existing Back UI test in CI |
| AC2 | T2 keeps the availability refresh | Call site inspected, integration test pending | Run the repository availability test |
| AC3 | T2 resets on a new query | Reset assertion passed | Run the new-query UI test in CI |

Next, check for missing automated coverage and run all unit tests locally. No device is connected. Local UI execution was skipped. No PR was created and the journal is unchanged. Reverting the commit restores the original Back bug.

## Separate variant · Transition quality

AC1 also requires a continuous return transition. The UI harness checks only the final state. Flag continuity as unverified for Step 5 to assess before deciding whether human observation is needed.

## Independent handoffs (simulated)

- **Routine refactor.** Extracted filter formatting. Compilation and the existing display test passed. No new helper tests. Step 5 should check final formatting across supported locales.
- **High-risk change.** Added a migration test using a saved selection from the previous schema. The selection survived migration and restart. The test passed before commit. Step 5 still needs the wider upgrade suite.
