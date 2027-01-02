# Private review of Favorites, B to C

**Major · High confidence · Disabled behavior failed.** FavoritesRoute.kt:42 enqueues a save from a notification even though the feature is off. The trace confirms the enqueue. It does not show whether the server persisted a record. Apply the same Boolean decision before either entry point can enqueue. Check both entry points with the flag off and on, asserting queue activity.

**Required evidence**

- Rotation — Satisfied for the supplied debug configuration. The Robolectric UI result shows pending text and exactly one outgoing request after rotation.
- Process restoration — Unverified. The rotation test cannot establish durable write count after process death. Simulate a lost acknowledgement after a successful server write, restore the pending operation and verify one persisted record after retry.
- Disabled behavior — Failed on the notification route. This and the missing restoration evidence block clearance.

**Advisory** — The screenshot shows success visually. Ask a TalkBack user to start a save, rotate while pending and confirm the pending and success announcements are understandable and occur once.

Relevant paths include Compose, navigation, rollout, shared queue retry and accessibility. No build configuration change was supplied. Only the provided evidence was inspected. Return the gate defect to Step 4, missing regressions to Step 5 and fresh CI validation to Step 6 through the caller. No changes, approvals or comments.
