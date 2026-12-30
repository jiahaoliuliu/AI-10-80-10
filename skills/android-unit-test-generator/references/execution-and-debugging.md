# Execution and debugging

Resolve the wrapper, Gradle project path, source set, product flavor, variant, configured test engine and supported filters. Inspect available tasks if unclear. Prefer targeted tasks over clean builds. Example only for a module exposing this task and filter:

```sh
./gradlew :feature:orders:testDebugUnitTest --tests 'example.orders.OrdersReducerTest'
./gradlew :feature:orders:testDebugUnitTest
```

Check exit status, discovered classes, per-run counts and current test reports. Separate executed passes, failures, skipped or disabled cases, absent sources, no matching tests, compilation errors, cached results and up-to-date tasks. A successful build alone does not demonstrate fresh execution. If fresh evidence is required, use a supported targeted rerun. Report blockers rather than inventing results.

| Symptom | Inspect before editing |
|---|---|
| Missing Main dispatcher | Rule lifecycle, construction order and scheduler ownership |
| Unfinished jobs | Long-lived collectors, unresolved gates and cancellation |
| Missing emission | Subscription readiness, replay, conflation, virtual time and actual producer |
| Unexpected mock call or missing answer | Argument equality, suspend signature, defaults and contract |
| Android method unavailable or resource failure | Source set, local harness and need for platform execution |
| Missing task or zero discovery | Module, flavor, variant, engine, filter and disabled annotations |
| Failure only in the suite | Leaked observers, global state, scheduler replacement and fixture reuse |

For suspected leakage, run each case alone and in the failing sequence. Confirm fixes with the affected suite. Keep meaningful failures visible and record the smallest reproducer with expected and observed behavior.
