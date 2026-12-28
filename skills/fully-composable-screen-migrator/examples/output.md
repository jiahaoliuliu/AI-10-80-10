# Illustrative handoff · Favorites

This example assumes a local JVM run and no connected device.

**Scope** — Screen migration. FavoritesFragment selects one renderer before starting work. The Compose path uses a ComposeView tied to the view lifecycle. Both paths use the same Fragment-scoped ViewModel contract. The item ID argument and details destination are unchanged.

- **AC1** Routing checks passed for unavailable, missing, OFF and ON settings. Only the chosen renderer starts.
- **AC2** Owner tests passed for a single load and impression across repeated renders. Device rotation and process restoration remain unverified.
- **AC3** State and callback tests passed for retry and item selection. Navigation and visual parity still need device evidence.
- **AC4** Session checks passed for a flag change, re-entry and access revocation.

**Remaining checks** — Run the same data through both paths. Compare screenshots for each state with large text, RTL and dark theme. Open a deep link, scroll, rotate and return from details with Back. Expect the same item and offset, accessible labels and no duplicate impressions. Repeat after process recreation and compare restored state with the original screen.

**Rollback** — Disable migration and reopen Favorites. Verify XML renders and Compose starts no work. Keep the availability gate. Retain the XML layout and adapter until rollout acceptance, expiry of the rollback window and explicit cleanup approval.
