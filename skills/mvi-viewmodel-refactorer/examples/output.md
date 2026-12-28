# Example handoff for Favorites

The [before and after models](../tests/fixture/Favorites.kt) illustrate a partial migration. The [checks](../tests/fixture/Checks.kt) exercise both APIs with the same inputs and expected results.

| Criterion | API change | Observable result |
| --- | --- | --- |
| AC1 | `refresh()` becomes `onEvent(Event.Refresh)` | Existing rows remain visible while loading. |
| AC2 | Completion uses the active request ID | Late responses cannot overwrite newer data or clear a pending request. |
| AC3 | Loading, rows and failure move into `State` | Failure retains rows. Retry starts one new request and clears the error. |
| AC4 | `open(id)` becomes `onEvent(Event.Open(id))` | One navigation callback carries the original ID. Reading state emits nothing. |

No new dependencies or compatibility adapters are needed for this fixture. In a host migration, revert callers and the API together. Android compilation, lifecycle collection, saved-state restoration and real dispatcher cancellation need separate host checks. See [scenarios](../tests/scenarios.md).
