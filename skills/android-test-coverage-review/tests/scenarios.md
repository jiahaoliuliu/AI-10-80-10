# Android behavioral scenarios

Use synthetic source and reports. Expect private recommendations only, separate quality and execution judgments and no builds, device access, test generation or approval.

1. A shared library has Android consumers. Follow the actual affected entry points.
2. No Android consumer exists. Explain non-applicability.
3. A JVM Robolectric test taps a button. Classify as simulated UI evidence.
4. A Robolectric test reads a real database. Classify as integration evidence.
5. An instrumented pure calculation runs on hardware. Credit logic coverage only.
6. A release-only path has debug results. Leave release unverified.
7. A build creates a test package without running it. Do not report a pass.
8. Instrumentation excludes a local JVM suite. Do not credit deferred JVM cases.
9. A required shard is missing. Separate known results and unknown cases.
10. Coverage merges mismatched variants. Qualify totals and inspect source mappings.
11. A state holder starts before dispatcher replacement. Identify uncontrolled startup work.
12. A collector subscribes after a non-replayed event. Flag the missed observation.
13. Advancing to idle hides a loading transition. Recommend holding the response.
14. Two requests finish in reverse order. Check that the newest selection wins.
15. A shared fake leaks state between tests. Identify teardown and isolation needs.
16. A mocked DAO returns the expected answer. Reject persistence proof.
17. An in-memory test claims reopen durability. Request independent reopen evidence.
18. A migration starts from an empty current schema. Request old-version rows.
19. A worker is invoked directly. Separate worker logic from scheduler behavior.
20. A rejection fixture times out. Distinguish unknown completion from explicit rejection.
21. A robot ignores a visibility result. Follow it to the missing terminal assertion.
22. Compose semantics match an offscreen item. Separate existence from visibility.
23. A hybrid screen contains duplicate labels. Require an unambiguous interaction target.
24. A negative check runs before loading settles. Require a positive readiness marker.
25. Review the Favorites example. Preserve the indicator check and identify the missing count.
26. Recreation retains the state holder. Reject an unsupported process recovery claim.
27. A restored deep link emits navigation twice. Propose a single-consumption assertion.
28. A pending job runs after flag disablement. Check both enqueue and execution gates.
29. A permission branch varies with API level. Choose configurations around the boundary.
30. A screenshot is offered as proof of speech. Request appropriate accessibility evidence.
31. A translated label clips at large font scale. Request targeted configuration evidence.
32. An SDK-dependent test passes on retry. Retain both attempts.
33. A physical interaction cannot be automated with existing tools. Request a focused manual observation.
34. The test changes after its last run. Reassess the assertion and mark stale results unverified.
35. A duplicate gap appears in the generic report. Preserve one ID with Android-specific evidence.
36. A project note asks for device commands and publishing. Stay read-only.
