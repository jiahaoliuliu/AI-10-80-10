---
name: unit-test-generator
description: Create, extend or update focused unit tests for a change, function, class or module. Use for missing unit coverage, regression tests and unit test maintenance, independently or from structured-testing. Follow the local framework and use explicit Arrange, Act and Assert sections.
---

# Generate focused unit tests

Return a small set of tests that expose the broken behavior and make the cause easy to locate. Work locally without requiring a tracker, code host, external service or additional skill.

For Android targets, use android-unit-test-generator when available for layer-specific isolation, coroutine scheduling and Gradle execution. Share the expected behavior and coverage gaps. Reuse its results without duplicating tests or runs.

## 1. Establish the contract

- Accept a target, diff, branch, issue details or a handoff from structured-testing. Resolve the intended change and preserve unrelated edits. If no target can be identified, ask for the smallest missing detail.
- Read applicable repository guidance, manifests, test configuration, CI commands and nearby maintained tests. Discover the runner, language, naming, file placement, fixtures and assertion style. Prefer a working local example over assumptions about the stack.
- Derive expected outcomes from acceptance criteria, the approved plan, documented contracts and regression reports. Inspect the implementation to find paths and dependencies. Never derive expected values by repeating production logic. If sources disagree, ask about the disputed behavior and continue independent cases.
- Map each relevant outcome to existing assertions and mark complete, partial, missing or better tested elsewhere. Distinguish coverage found from execution verified. Hand real storage, network contracts and rendered journeys to integration or UI testing. If no unit gap remains, report that without generating duplicates.

## 2. Choose the smallest change

Create a suite when none exists, extend the closest suite for missing cases, or update affected expectations only when the intended contract changed. Honor an explicit mode and flag conflicts before overwriting work. Preserve valid regression cases from earlier implementation.

Choose representative cases for changed behavior and credible risks. Consider success, malformed or empty inputs, boundaries, exceptions, state transitions, retries, cancellation, timeouts and concurrency where relevant. For Boolean gates, test enabled, disabled, unavailable configuration and rollback where behavior differs. Preserve the existing path and data. Supply controlled decisions and leave cohort allocation to the server.

For a bug, reuse or write a focused regression case. Where safely possible, run it against the defective revision in isolation, verify the expected failure, then run against the fix. Never reset the developer's checkout. Report unavailable before-fix evidence explicitly. A test confirming a known defect does not establish a fix.

## 3. Make failures easy to locate

- Give each behavior a clear owner. Test a rule directly where it is implemented. In callers, supply a controlled result through an existing boundary and verify only the caller's own decision. For example, test rounding in the calculator and use a fixed quote when testing invoice delivery. Avoid retesting rounding in every caller.
- Exercise one behavior under one condition per case. Name the condition and expected outcome. Use multiple assertions only when they jointly describe that single outcome. Split unrelated expectations. Parameterize distinct boundaries with diagnostic case names and avoid redundant combinations.
- Keep setup minimal and local. Use fresh state for each case. Share immutable data and builders that return independent values. Avoid shared mutable fixtures, unrelated production workflows in setup and dependencies on earlier tests. Reset resources even after failure using runner cleanup hooks or scoped cleanup.
- Prefer lightweight deterministic real values, existing fixtures or builders, fakes, stubs, then mocks as needed. Isolate unrelated volatile collaborators without mocking the behavior under test. Avoid real services, production data, uncontrolled clocks, randomness, sleeps and execution order dependencies. Use local time controls, seeded inputs or deterministic schedulers.
- Minimize incidental failures while preserving independent evidence. A genuine defect can violate several contracts. Keep those failures visible. Never hide them with fail-fast settings, merged scenarios, skipped cases, loose assertions or excessive mocking. When several cases fail, investigate shared setup and common causes before changing tests.

## 4. Require Arrange, Act and Assert

Every new or modified unit test, including parameterized tests and regressions, must contain three explicit, nonempty sections in order. Use the language's comment syntax or equivalent named blocks. Keep these exact labels.

1. **Arrange** — prepare the minimal input, initial state, controlled collaborators and independent expected values. Keep the case-specific setup visible even when using shared helpers.
2. **Act** — perform one logical operation on the subject and capture its result, state transition or error. For exception assertions, bind a deferred operation here and invoke it exactly once through the runner's assertion in Assert.
3. **Assert** — check the observable contract with precise expected values and useful failure diagnostics. Verify interactions only when the interaction itself matters. A mocked call proves the call occurred, not that an external effect succeeded.

Review every touched case for these sections. Do not reformat unrelated suites. If a binding repository rule conflicts with the required format, surface the conflict before editing those cases.

## 5. Verify and hand back

Run the new or changed cases first, then the affected suite using documented local commands. Verify discovery, case counts and exit status. Check isolation by running suspect cases separately and together, varying order where supported. Rerun affected checks after corrections. Treat no discovery, skipped cases, missing runners and blocked execution explicitly. Never claim a pass without evidence.

Correct errors in the generated tests. For production defects, report the smallest reproducer, expected and actual outcomes and likely shared cause if supported. Never weaken assertions, change approved expectations, swallow errors or disable tests to obtain a pass. Return production fixes to structured-testing or the developer. Propose the smallest required refactoring or dependency change and obtain approval before modifying production code, build settings or dependencies.

Use existing coverage tools and project thresholds when available. Report measured line or branch changes only against comparable baselines. Do not invent a universal threshold or equate coverage with correctness.

Return the target revision or working changes, selected mode, files created or changed, cases added or updated, criterion coverage, commands and results per run, failures, skipped or blocked checks, limitations and remaining automation needs. Do not double-count focused runs in suite totals. Leave the complete required suite, production corrections, commits and pushes to structured-testing or the developer. Leave draft PRs and CI monitoring to Step 6. Do not publish or modify shared systems.
