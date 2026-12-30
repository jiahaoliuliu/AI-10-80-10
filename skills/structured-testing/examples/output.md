# Favorites · Illustrative local report

Simulated branch feature/favorites at abc1234 plus an uncommitted journey test. The local test profile uses an isolated store. Build and lint passed. All 42 unit tests passed, including the duplicate-request regression and gate checks.

| Criterion | Evidence | Remaining work |
| --- | --- | --- |
| AC1 | Added a save-and-refresh journey. Test discovery found it. | Execution pending in the CI journey job |
| AC2 | Two taps while saving produced one request | None identified |
| AC3 | Disabled access, fallback and re-enablement checks passed. Saved data survived rollback. | None identified |

No manual checks identified. The local-only request is complete. No commits, pushes, PR or note writes. CI has not run. Before delivery, verify the final committed revision and confirm the journey job runs on that head.

## Variant B · Ready for structured review

Simulated commit `def5678` adds the save-and-refresh journey. The remote task branch matches that revision. Build, lint and all 42 unit tests passed on the final tree. AC2 and AC3 retain their passing results. AC1 is pending in the queued journey job for `def5678`. No manual duplication is needed.

After a timeout, lookup confirmed [draft 42](https://example.org/demo/pull/42) targets main from feature/favorites at `def5678`. No second draft was created. The description includes the feature toggle fallback and rollback instructions. The existing note records the revision and [CI run](https://example.org/demo/runs/42) once. Begin Step 6. Keep the draft until review and required CI succeed.

## Variant C · Blocked

Build, lint and all 42 unit tests passed. AC1 remains unverified locally because the selected UI runner lacks its environment. AC2 and AC3 passed. Restore the test environment and rerun the selected journey. Revalidate the revision before delivery. No PR was created.

## Variant D · Failed

41 unit tests passed and the AC2 regression failed. Two taps sent two requests. AC3 passed and AC1 is pending. Reproduction on the base sent one request. Three attempts addressing tap handling, request ordering and state restoration did not resolve the failure. Preserve the assertion and report the reproduction to the developer. No PR was created.
