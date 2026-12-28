# Migrate Favorites inputs

In the Favorites example, replace `refresh()` and `open(id)` with a single typed event handler. Expose one immutable state snapshot. Keep request completion internal to the data flow. Preserve the existing latest-request-wins policy and the host’s navigation callback.

- AC1 — Start with an empty list. A refresh retains existing rows while loading.
- AC2 — When two requests overlap, only the newest may update state. Ignore stale successes and failures.
- AC3 — A failed refresh retains rows and allows retry. Count one request for each refresh.
- AC4 — A tap opens the requested restaurant once. Rendering the current state again must not repeat navigation.

Keep the example independent of Android framework dependencies. Avoid changing the data source or introducing a new library.
