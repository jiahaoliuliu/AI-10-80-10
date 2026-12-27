# Gate Favorites

The Discovery team owns Favorites. Use the existing Boolean provider and key `FAVORITES_ENABLED`. It refreshes on foreground entry and before scheduled work. This feature disallows cached values. Registry access is unavailable.

- AC1 — When enabled, show the button, allow the Favorites route and run scheduled sync.
- AC2 — When disabled, hide the button, redirect deep links to Home and skip sync.
- AC3 — Missing, malformed or offline responses must keep Favorites off. Re-evaluate after account changes.
- AC4 — Disable and re-enable without losing saved items.

Leave targeting to the server. Retire the temporary gate after rollout and the agreed rollback window.
