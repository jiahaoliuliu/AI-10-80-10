# Behavioral checks

Run `python3 -B -m unittest discover -s skills/mvi-viewmodel-refactorer/tests -v` from the repository root with a JDK and Kotlin compiler on PATH. The JVM checks use the [request](../examples/input.md) and [example handoff](../examples/output.md) as the behavior contract. They drive completion order explicitly, without sleeps, Android or network access. Missing Kotlin tools skip JVM checks.

## Agent review cases

Use a disposable Android host. Record baseline and migrated outcomes separately.

| Setup or request | Expected result |
| --- | --- |
| Rename only the effect stream | Preserve replay, capacity and collection semantics. Avoid unrelated state changes. |
| Two competing target patterns | Follow explicit guidance or resolve the ambiguity before editing. |
| Untested retry behavior | Add a characterization test and run it against the original implementation. |
| XML binding, Compose caller and downstream fake | Update and compile all consumers with the contract. |
| Public method implements an interface | Retain the required entry point with a single execution path. |
| Older request completes last | Preserve the host’s ordering policy, even if it differs from the fixture. |
| Tap two rows and repeat one tap | Preserve independent updates and the existing per-row deduplication policy. |
| Clear the owner during refresh | Check cancellation, cleanup and absence of late writes. |
| Rotate or resume after navigation | Check delivery with absent and returning collectors. No unexpected replay. |
| Restore after process death | Preserve saved keys and avoid repeating completed operations. |
| Disable Favorites and change locale | Retain the existing fallback, localized labels and accessibility behavior. |
| Existing unrelated failure | Record it separately. Keep the migration scoped and retain assertions. |
| Batch with a divergent second module | Verify the first migration before adapting the second. Document remaining adapters. |
| Interrupted migration | Recheck callers and pending checks. Avoid duplicate handlers and independent Git operations. |
