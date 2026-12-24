# Example output

## Search filters on return

- **Start here.** Open `app/SearchScreen.kt` at the resume handler. It calls refresh even when the user returns from a detail screen.
- **Trace.** Resume → `SearchModel.refresh()` → `FilterStore.clear()` → `load(filters.current)`.
- **Where the selection disappears.** In `app/SearchModel.kt`, clearing happens before the load. In `app/FilterStore.kt`, clearing replaces the selection with an empty set. This explains why the refreshed query loses “Open now.”
- **Coverage gap.** `app/SearchModelTest.kt` checks the initial selection. It does not exercise returning from details.
- **First check.** From the repository root, run `./gradlew :app:testDebugUnitTest`. I found this command in the README and could not run it here. A passing initial-state test would still leave the Back behavior unverified.

### Possible follow-ups

Trace the new-search entry point, inspect state restoration after rotation, or design a return-from-details regression test.
