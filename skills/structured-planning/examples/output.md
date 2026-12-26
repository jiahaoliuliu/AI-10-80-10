# Example output

## Plan v1 · Awaiting approval

Keep the current selection on return, reload availability and reset filters only for a new query.

### Scope and evidence

The supplied Step 2 checkout matches DEMO-42 on `DEMO-42/preserve-search-filters` against `origin/main`. In `app/SearchScreen.kt`, resume calls refresh. In `app/SearchModel.kt`, refresh calls the reset defined in `app/FilterStore.kt` before loading. New searches share that path. The current model test covers initial selection only. Exclude process death and saved searches.

### Design decision

Skipping refresh avoids a load but leaves stale results and violates `app/README.md`. Moving the reset to the new-query path preserves fresh results with the existing load cost. The main risk is carrying a stale filter into another query. If that happens, revert the model change and retest both paths. Reverting also restores the original Back bug. No stored data migration is needed.

### Ordered tasks

Discovery is complete from the supplied fixture. All execution is pending, directly by the developer or implementing agent. No specialized skill is needed.

- T1 — In `app/SearchModelTest.kt`, cover return, changed availability and new queries using the fake. Run the module tests and confirm that the return regression is reproduced before editing production code.
- T2 — After T1, move the reset in `app/SearchModel.kt` to `newSearch()` before refresh. Confirm that refresh still reloads with the current selection.
- T3 — After T2, use the configured Android environment to run `./gradlew :app:testDebugUnitTest` and `./gradlew :app:lintDebug`. Expect passing tests and no lint errors. Check the flows below on a debug build.
- T4 — After T3, review the diff for regression coverage under the Search team guide. Confirm both files remain covered by the base branch’s `.github/CODEOWNERS`. Request Search review during delivery.

If the Android environment is missing, inspect both call paths and the assertions manually. Leave automated and device checks pending until CI and a debug device are available.

### Acceptance coverage

| Criterion | Tasks | Check | Expected result |
| --- | --- | --- | --- |
| AC1 | T1, T2, T3 | Select Open now, open details and press Back | Open now remains selected |
| AC2 | T1, T2, T3 | Close a place in the fake while viewing details, then return | The closed place disappears and an open place remains |
| AC3 | T1, T2, T3 | Start a new query with the filter selected | Selection clears and matching closed places can appear |

### Decision

No blockers in the supplied evidence. No changes made or checks run. Do you approve v1 or want revisions?

## Plan v2 · Awaiting approval

Keep v1 and extend T3 for AC1. Start with Open now off, open details and press Back. Expect the filter to remain off and refreshed results to include matching closed places. This checks that the fix preserves the prior selection instead of forcing the filter on. Do you approve v2?

## After explicit approval · Approved

Hand off v2 with AC1–AC3 and the extra T3 check. Watch for selection leaking into a new query. Start with T1 once implementation is requested. All execution and verification remain pending.

> Would you like to save the approved implementation plan?
>
> A. Update the existing task note from Step 2.
>
> B. Choose another existing note.
>
> C. Skip documentation.

No note has been opened or changed. Waiting for your choice.

**After choice A and successful readback.** Saved v2 under the original Step 2 entry. The existing progress note is unchanged.

```markdown
- DOING [[DEMO-42 Preserve search filters]]
  - Reproduced on Android.
  - Approved plan · v2
    - Preserve filters on Back. Reload availability to avoid stale results.
    - T1 Add regression tests. T2 Reset only on new queries.
    - T3 Run module tests, lint and device checks. T4 Review coverage and ownership.
    - AC1 Back preserves both on and off states.
    - AC2 A newly closed place disappears while an open place remains.
    - AC3 A new query clears the selection.
    - Risk of carrying filters into a new query. Revert the model change if needed.
    - Implementation and verification pending. Begin with T1 when requested.
```

**After choice B.** Use only the specified DEMO-42 Notion page. If the page is ambiguous, ask for its link before saving. Leave Logseq untouched.

**After choice C.** Skipped documentation. Plan v2 remains approved.

**Saving enabled.** With a verified Step 2 target, save and verify v2 after approval without the question above.

**Saving disabled.** End with the approved handoff. No prompt or note access.
