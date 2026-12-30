---
name: android-unit-test-generator
description: Create, extend or update focused Android unit tests in Kotlin or Java. Use for ViewModels, MVI reducers, use cases, repositories, mappers, reactive streams, coroutine scheduling and Gradle unit test diagnosis. Route real component interactions and rendered UI journeys to integration and UI testing.
---

# Generate Android unit tests

Work independently or as the Android companion to unit-test-generator. Accept a target, diff, issue details, approved plan or Step 5 report. Keep edits scoped to relevant test sources. Never independently change production code, add dependencies, alter build configuration, commit, push or update shared systems.

## 1. Discover the contract and harness

Read applicable repository guidance, module build files, version catalogs, source sets, test fixtures and nearby maintained tests. Identify the owning module, language, variants, architecture and runner. Use existing conventions for names, assertions, imports, mocking, async rules and parameterization. Do not prescribe a particular library. Inspect the active configuration when examples conflict. Ask about unresolved choices that affect correctness.

Map each expected behavior to its acceptance criterion, owning component, existing assertions, missing cases and execution environment. Derive expected results from approved behavior independently of implementation. Reuse earlier regression cases. Create a suite for an uncovered target, extend the closest suite for gaps or update expectations only after an approved behavior change. Report sufficient coverage without adding duplicates.

## 2. Choose the narrowest reliable test

Read [architecture and isolation](references/architecture-and-isolation.md) to classify behavior by responsibility. Prefer local JVM tests for deterministic logic. Use existing Robolectric infrastructure only for behavior it can represent faithfully. Distinguish device-dependent instrumentation from pure unit tests. Return real collaboration gaps to integration-test-generator and rendered behavior to UI testing. Work without companion skills by describing the missing checks.

For bugs, reproduce the defect where safely possible against an isolated prior revision. Confirm the test fails for the intended reason and passes with the fix. Never reset a working checkout. Record missing before-fix evidence.

## 3. Generate independent tests

Read [mocking and fixtures](references/mocking-and-fixtures.md) when selecting dependencies and [coroutines and flows](references/coroutines-and-flows.md) for asynchronous paths. Name the condition and outcome. Give every new or changed test, including parameterized and exception cases, exactly three explicit, nonempty sections in order.

- **Arrange** — prepare minimal independent inputs, expected values, controlled dependencies and observers. Defer construction if initialization is the behavior under test.
- **Act** — trigger one logical behavior through the public contract. For exception assertions, bind the operation here and invoke it exactly once in Assert.
- **Assert** — check the observable outcome precisely. Group only assertions describing that outcome. Use interaction checks only when the interaction itself matters.

Use language-appropriate comments or named sections. Keep setup for the case visible. Put cleanup in lifecycle hooks or scoped resource management that runs even on failure. Split unrelated behaviors. Isolate other components' decisions so a defect points to its owner. Preserve distinct broken contracts even when one cause explains several failures.

## 4. Execute and hand back

Follow [execution and debugging](references/execution-and-debugging.md). Run focused tests and then the affected module suite. Fix test defects and rerun. Never weaken assertions, change the contract, skip failures or silently retry to obtain a pass. For hardcoded dependencies or inaccessible scheduling, propose the smallest testability change and wait for approval.

Return revision or working changes, module, variant, language, architecture, detected tools, files and cases created or changed, criterion coverage, commands, results per run, skips, cache status, cleanup, blockers and next steps. Separate observed results from inferred causes. Do not count the same focused run twice. Leave production fixes, full project validation and delivery to structured-testing or the developer.
