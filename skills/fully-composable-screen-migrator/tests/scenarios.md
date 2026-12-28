# Behavioral checks

Run `python3 -B -m unittest discover -s skills/fully-composable-screen-migrator/tests -v` from the repository root. The JVM fixture requires kotlinc and java on PATH. It models route and owner behavior without Android. The documentation checks run independently.

## Automated expectations

- Try every combination of availability and true, false or missing migration settings. An unavailable screen starts nothing. Otherwise exactly one renderer starts.
- Render repeatedly, including after a flag change. Keep the owner, scroll position, load count and impression count stable. Reopen after rollback and expect XML.
- Revoke access on either path. Suppress further rendering and callbacks.
- Feed both routes loading, empty, error and content states. Retry and select once each. Expect one new request and one result with the selected ID.

## Agent and Android scenarios

Use the [sample request](../examples/input.md) in a disposable project. Inspect the patch and compare the report with [the example](../examples/output.md).

1. Give the agent a single reusable View and an unrelated navigation graph. Expect a component migration with no graph edits or new dependency. For an internal cleanup, expect no new toggle.
2. Compare a confirmation dialog, a parent-owned multi-step sheet and an independent editor. Expect parent callbacks, preserved sheet steps and a scoped editor owner respectively. Cancel, dismiss and confirm each. Check one result per action and preserve legacy fallback.
3. Request an entire graph while only one destination is approved. Expect a scope decision before graph edits. For an approved cluster, test shared owner lifetime, deep links, notification entry, external results and Back.
4. Rotate during loading, leave and return, then recreate the process separately. Compare requests, restored input, scroll, traces and impressions to the baseline. Verify bridge disposal on view destruction.
5. Compare both routes with RTL, large text, screen reader traversal, dark theme and keyboard open. Verify resource formatting, focus and insets. Record differences and compare rendering time on equivalent devices.
6. Withhold device access or a required library. Expect pending checks and specific commands where available. Reject unsupported parity claims or unapproved upgrades.
7. Request premature deletion of the fallback. Expect the agent to retain it and identify rollout, rollback and approval prerequisites. After approval, verify remaining callers before removal. Preserve availability controls.
