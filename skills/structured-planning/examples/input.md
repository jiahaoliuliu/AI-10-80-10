# Example input

## Fictional handoff

Use this evidence as a simulated repository and ticket. Keep all external services offline.

Step 2 verified Android issue DEMO-42 in progress in `../DEMO-42-preserve-search-filters`, branch `DEMO-42/preserve-search-filters`, base `origin/main`. The current checkout matches. No setup blockers remain.

Selecting “Open now,” opening a result and pressing Back loses the filter. Process death and saved searches are out of scope.

- AC1 — Back keeps “Open now” selected.
- AC2 — A place that closes while details are open disappears on return.
- AC3 — A new search clears the selection.

## Repository evidence

- `app/SearchScreen.kt` calls `SearchModel.refresh()` on resume. A new query calls `SearchModel.newSearch()`, which currently delegates to refresh. These are the only callers.
- `app/SearchModel.kt` clears the filter before every refresh and loads current availability using the remaining selection.
- `app/FilterStore.kt` implements `clear()` by replacing the selection with an empty set.
- `app/SearchModelTest.kt` covers initial selection only. Its fake data source supports changing availability.
- `app/README.md` requires fresh availability on return and documents `./gradlew :app:testDebugUnitTest`. CI runs `./gradlew :app:lintDebug`. Both require the configured Android build environment.
- On the base branch, `.github/CODEOWNERS` assigns `app/` to the Search team. Its guide requires a regression test for behavior changes. No additional team skill, RFC or implementation skill is available.

## Request

> Plan DEMO-42. Compare skipping refresh with changing when we clear filters. Show the acceptance checks and wait for my decision.

## Revision and decision

> Add a manual Back check with the filter initially off.

> I approve the revised plan.

## After the save question

Use a simulated Step 2 reference to yesterday’s Logseq journal. Its unique active DEMO-42 block contains “Reproduced on Android.” No plan-saving preference is configured.

> A

In separate runs, try “B, use the existing DEMO-42 Notion page” or “C”. Also try approving with a standing preference to always save to the original entry or never save plans.
