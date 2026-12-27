# DEMO-42 v2 · Illustrative handoff

The implementation is in the expected worktree. T1 and T2 are complete. T3 still needs a device. T4 found only the two expected files under Search ownership.

The original suite passed. The added Back test failed because refresh cleared the selection. In `app/SearchModel.kt`, only newSearch now resets filters. The availability load still runs. Regression coverage is in `app/SearchModelTest.kt`.

| Criterion | Automated evidence | Step 5 |
| --- | --- | --- |
| AC1 | Model tests passed for both initial selection states | Run the existing Back UI test on CI |
| AC2 | Repository integration test passed with one newly closed and one open place | Include in the full regression run |
| AC3 | Model test passed for reset on a different query | Run the existing new-query UI test on CI |

In this example, `./gradlew :app:testDebugUnitTest` and `./gradlew :app:lintDebug` passed after the fix. If a new query retains filters, revert the model change and retest both paths. That rollback restores the original Back bug.

Resume T3 on the CI device. The failing T1 test and T2 fix formed one green increment. Commit `abc1234` was pushed immediately and verified on the task branch. T3 and T4 produced no additional file changes. Draft [PR #42](https://example.org/demo/pull/42) targets main at that revision. No journal update was made. All identifiers and results here are simulated.

## Separate variant · Only when transition quality is required

**AC1 · Pending human observation.** The UI harness checks the final state only. On a debug device with normal animation settings, open a result from a filtered list and go Back. Watch the transition for a visible flash of unfiltered content or a jump in the list. Expect a continuous return to the filtered list. Clear the test search afterward. Keep selection and availability assertions automated.
