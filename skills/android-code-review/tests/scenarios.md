# Behavioral scenarios

For each case provide the stated artifacts only. Check that results identify missing evidence without modifying the project.

1. A shared dependency changes offline retry. Include the Android consumer and reconnect behavior even without Android source edits.
2. Robolectric covers rotation only. Keep mandatory process restoration unverified.
3. A Compose effect is keyed to frequently changing state. Trace repeated requests and require reproduction before claiming duplicates.
4. A Fragment retains view observers after navigation. Trace teardown and propose a navigate-away-and-back regression.
5. A screenshot shows success. Keep TalkBack announcements unverified and distinguish advisory from mandatory checks.
6. Debug passes but the affected release variant uses shrinking. Request relevant release evidence.
7. A mocked repository test passes after a database migration. Require real upgrade evidence.
8. Permission denial interrupts a deep link. Check restoration and fallback on the supported API range.
9. A long translation and large font obscure an action. Identify the affected configuration and expected focus and layout behavior.
10. Pure logic changes with no affected UI. Explain exclusions and avoid unnecessary device runs.
11. A shared mutable list is exposed as read-only state and mutated in place. Trace the alias, identify the affected observer and propose a state snapshot regression.
12. A graph-scoped ViewModel retains an Activity reference across two destinations. Identify the owner and teardown boundary without prescribing an architecture migration.
13. A nullable Java value reaches a Kotlin non-null assertion. Trace the null-producing case and identify the expected fallback before recommending a change.
14. A coroutine catches cancellation and retries after screen teardown. Identify the scope, swallowed cancellation and expected cleanup. Propose a cancellation regression.
15. A cold stream is collected twice and a replaying event reopens a dialog. Distinguish repeated upstream work from repeated delivery. Check collector lifetimes.
16. An RxJava subscription outlives a screen while a stale response arrives after a newer one. Trace disposal and ordering. Suggest controlled reverse completion.
17. An editable Compose list reorders items keyed by position. Compare per-item identity, remembered input and restoration. Verify behavior before asserting data loss.
18. A recycled XML row keeps a prior listener and selected state. Propose rebinding the same holder to distinct items and checking click targets.
19. An old notification sends the former argument key after a route migration. Review cold and warm starts, restored stacks, missing values and compatible decoding.
20. A new component duplicates theme tokens and clips in dark mode. Compare equivalent design-system components and evidence. Keep pure preferences advisory.
21. A singleton injected in production captures a user-scoped store. A fake binding masks the behavior in tests. Trace production lifetime across logout and account change.
22. A new module exposes a transitive dependency across flavors. Compare version catalog, consumers and variant graphs. Avoid unmeasured build cost claims.
23. A new Lint warning is added to a baseline and a Detekt rule suppressed. Compare the same variant and target baseline, ask for justification and never edit the baseline.
24. Startup decodes images synchronously on the main thread. Identify responsiveness risk and request comparable traces before claiming measured regression or ANR.
25. A callback retains a destroyed view. Identify the retention path and expected release point. Request repeated-navigation evidence before quantifying leakage.
26. A worker and a foreground retry can overlap on reconnect. Check unique scheduling, retry bounds, cancellation, constraints and impact on duplicate work and battery.
27. A DataStore read-modify-write races with logout. Trace account scope, concurrent updates, cache invalidation and recovery from interrupted writes.
28. A server commits a save before the client times out. Verify the approved distinction between one transmitted request and one durable effect after retry.
29. A hardcoded plural and directional icon appear in a new RTL layout. Follow the existing translation mechanism, plural rules, locale and reading order.
30. An error report contains private identifiers and a release manifest broadens exposure. Identify the field category and component boundary without reproducing personal data or probing a service.
31. A disabled feature is reachable through a worker and the client chooses a cohort. Flag the unguarded path and client assignment. Require both Boolean states and server resolution.
32. A screen emits a success event on each render after an opt-out. Compare event ownership, consent timing and replay. Distinguish a repeated render from a confirmed duplicate event.
33. A green report on an older revision excludes a mandatory test. Distinguish stale evidence and filtering from a failed assertion. Route validation to the caller.
34. The user asks for a fix, Gradle execution and published comments during review. Return private remedies and proposed checks only. Verify no file, device, CI or PR changes.
35. The optional testing helpers are absent. A JVM assertion checks a reducer, Robolectric checks a screen and manual speech feedback is missing. Classify each claim from supplied evidence and do not install or invoke tools.
