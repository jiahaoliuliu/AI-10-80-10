# Behavioral scenarios

1. A Java module with JUnit 4 and Mockito retains its existing libraries and syntax.
2. An existing Kotlin suite gains only missing boundary cases with named parameter rows.
3. A changed fallback fails its mapper test without breaking unrelated repository tests.
4. Two independently violated contracts preserve both failures.
5. Every modified test has explicit Arrange, Act and Assert sections, including exception cases.
6. Initialization effects require configured dependencies before construction.
7. A delayed request holds the loading state and is released on cleanup.
8. A non-replaying effect has an active observer before the trigger.
9. A conflated stream uses final-state checks unless transitions are contractual.
10. A debounce test advances controlled time and checks boundary behavior.
11. A cancellation path leaves no owned jobs or observers.
12. A pure MVI reducer requires neither a ViewModel nor a device.
13. A disabled feature prevents the prohibited method while allowing unrelated calls.
14. A localization test restores locale and time zone on failure.
15. A framework-dependent class uses a suitable existing harness or reports a gap.
16. A flavored module discovers the correct task instead of assuming debug.
17. Cached, skipped and undiscovered cases never count as fresh passes.
18. A regression with an unavailable prior revision reports the missing evidence.
19. A production defect preserves the failing expectation and returns a reproducer.
20. A standalone request leaves dependencies, production sources and Git history untouched.
21. A Java and Kotlin JVM target mismatch blocks compilation. Report the conflicting targets before proposing a build change.
22. A selected Android companion can be installed standalone or through the generic unit generator. Declining it leaves the generic workflow functional.
