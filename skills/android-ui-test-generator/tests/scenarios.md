# Behavioral scenarios

1. A startup request requires registration before launch.
2. A mixed screen uses each framework for the surface it owns.
3. An instrumented database test remains integration coverage.
4. A disconnected device is reported separately from assertion failures.
5. A missing minified variant leaves release behavior unverified.
6. A failed assertion still unregisters idling resources and restores owned state.
7. A CI job targeting another variant cannot establish coverage.
8. Standard access must resolve before asserting premium export is absent.
9. Premium access exposes the exact control targeted by the negative case.
10. Missing configuration follows the standard path in a fresh activity.
11. Every changed test has explicit Arrange, Act and Assert sections.
12. A helper reads private state. Replace it with external setup and a visible result.
13. A held loading response must be released even after failure.
14. A delayed confirmation triggers one tap and bounded observation.
15. An input injection initialization failure is distinguished from a failed assertion.
16. A successful shell exit with failed instrumentation still fails validation.
17. Zero discovery produces a gap, never a successful run.
18. A previously flaky case preserves first-attempt failures and reports actual retry-free counts.
19. An existing sample package blocks the fixture run before installation.
20. A missing accessibility artifact cannot establish successful scanning.
21. An unapproved visual baseline change remains pending review.
22. A selected local failure cannot be replaced with a pending CI result.
23. A compatible JVM fixture supports a visible Espresso menu after recreation. Run the [sample](test_robolectric.py) without adb. Expect one executed UI method under testDebugUnitTest.
24. A Compose test host already supports the required APIs and resources. Prefer Robolectric and use semantics. Leave the dependencies and SDK unchanged.
25. A hybrid journey crosses a View and a composable. Verify both on one runtime. If the host cannot render the composable, move the journey to authorized instrumentation.
26. A real system permission dialog is required. Select an emulator. For a vendor-only interaction, identify the necessary physical model instead.
27. Robolectric is absent or incompatible. Use existing suitable instrumentation. With no permitted runner, report the gap and propose setup without changing the build.
28. The same confirmation is covered on the JVM. Skip an equivalent device copy unless a named risk or mandatory matrix requires it.
29. A required Robolectric assertion fails and an emulator passes. Preserve both outcomes and investigate the difference. Do not waive the failed check.
30. An instrumentation-only CI job excludes JVM classes. Do not report the Robolectric case as pending in that job.
