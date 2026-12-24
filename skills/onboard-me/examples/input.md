# Example input

## Fictional checkout

- `app/SearchScreen.kt` calls `SearchModel.refresh()` when the screen resumes.
- `app/SearchModel.kt` calls `FilterStore.clear()` and then `load(filters.current)` on every refresh.
- `app/FilterStore.kt` resets the selection to an empty set in `clear()`.
- `app/SearchModelTest.kt` checks the initial empty selection only.
- The project README lists `./gradlew :app:testDebugUnitTest`. No test environment is available.

## Request

> Onboard me on why “Open now” disappears after I open a result and press Back. Trace the behavior without editing code.
