# Example handoff for Favorites

Illustrative result for the [request](input.md). The executable example uses a [Python state model](../tests/favorites_loading.py). Android rendering checks remain pending.

- AC1 — Initial loading selects three rows, one animation clock and one status announcement on entry. Repeated renders do not repeat it.
- AC2 — Refresh retains the list, paging adds a footer, and a pending image uses a single image slot.
- AC3 — Terminal states release the clock. A page error retains the restaurants and retry returns to the footer.
- AC4 — Reduced motion keeps the row count with zero clocks. An inactive screen also uses zero clocks.
- AC5 — The disabled feature selects the existing fallback with no skeleton or loading announcement.

Run the [behavioral checks](../tests/scenarios.md) for the model. In the host app, compare light and dark screenshots at a fixed animation frame, verify list position and Back navigation, and check announcements with a screen reader. No app build, device or Git operation is part of this example.
