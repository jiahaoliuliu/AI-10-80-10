# T1 · Example handoff

Component mode matches the existing Views toggle. The host retains ownership. No new module, route, database, network call or dependency is required.

- AC1 — [FavoriteState](../tests/fixture/FavoriteState.kt) computes the requested value. [State checks](../tests/fixture/StateChecks.kt) cover both directions.
- AC2 — The same checks cover both pending states. [FavoriteButton](../tests/fixture/FavoriteButton.kt) disables the control while pending.
- AC3 — [RestaurantRow](../tests/fixture/RestaurantRow.kt) binds the label and state to the component. Host compilation checks API compatibility only. An Android UI test still needs to verify rendering, one callback per click after rebinding, and the visible state before and after the host responds.

The example covers Kotlin compilation and state behavior. Android runtime behavior and the real consuming app build remain unverified. Hand off that evidence to the parent without performing Git operations.
