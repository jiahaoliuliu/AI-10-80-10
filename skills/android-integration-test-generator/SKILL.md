---
name: android-integration-test-generator
description: Create, extend, run or diagnose Kotlin and Java Android integration tests across real components such as HTTP clients, repositories, Room migrations, DataStore, dependency injection graphs and workers. Use independently or with integration-test-generator in Step 5. Route isolated logic to unit testing and rendered journeys to UI testing.
---

# Generate Android integration tests

Accept a target, diff, issue, approved plan or testing report. When invoked by another skill, reuse its coverage findings, execution preferences and results. Work independently if no parent is installed. Limit changes to relevant test sources and test fixtures. Leave production fixes to the developer or coordinating workflow. Obtain explicit authorization before changing dependencies, build configuration or tools.

## 1. Find the missing interaction

Read project instructions, module build files, version catalogs, source sets, test runners, flavors, CI filters and nearby maintained tests. Match Kotlin or Java, architecture, naming, assertions and existing infrastructure. Respect explicit overrides. Ask about conflicting contracts that change the expected result while continuing independent work.

Map each changed acceptance criterion to a public entry point, real participants, expected outcome, independent observation and existing evidence. Inspect unit test doubles to locate interactions they bypass. Check what existing integration and UI tests actually assert. Distinguish tests present from tests run on this revision.

Use [integration boundaries](references/integration-boundaries.md) to decide whether to reuse, extend, create or redirect a case. Change expectations only for an approved contract change. If coverage suffices, return the relevant evidence and any execution gap.

## 2. Choose the smallest faithful environment

Follow [execution and isolation](references/execution-and-isolation.md) before allocating resources. Discover the exact Gradle task, source set, variant, runtime and target. Prefer a local JVM when it exercises the actual contract, then existing Robolectric support where faithful, then instrumentation on a suitable emulator or physical device. Choose CI separately as a place to run a verified configuration.

Keep both sides of the claimed interaction real. Replace unrelated external dependencies at the edge. Load only relevant guides.

- [Networking](references/networking.md) for wire contracts, responses and retries.
- [Persistence and migrations](references/persistence-and-migrations.md) for Room, SQLite, preferences, DataStore and repository consistency.
- [Dependency injection](references/dependency-injection.md) for graph resolution and lifecycle scopes.
- [Background work](references/background-work.md) for scheduling, constraints and worker outcomes.
- [Asynchronous testing](references/asynchronous-testing.md) for coroutines, Flow, RxJava and concurrent operations.

Confirm isolation, synthetic identities, temporary storage and cleanup before setup. Never contact production, use customer data, expose secrets or trigger real transactions or notifications. If a safe harness is unavailable, supply the missing setup steps and mark execution blocked.

## 3. Generate independent cases

Give each case a name identifying its condition and expected outcome. Keep one diagnostic purpose per test. Separate distinct contracts so a broken request path need not fail every database case. Share immutable builders, never mutable state across tests. Cover representative failures justified by the change.

Require exactly three explicit, nonempty sections in order in each new or modified test, including parameterized and error cases. Use project-appropriate comments or named blocks.

1. **Arrange** — initialize isolated inputs and real collaborators. Set expectations from requirements or independent fixtures. Register cleanup immediately after each allocation.
2. **Act** — perform one logical interaction through the public entry point. A retry or competing pair of writes may form one scenario when that sequence is the behavior.
3. **Assert** — inspect the actual request, persisted state, emission, graph identity or error. Check related effects only when they establish the same outcome. For absence, wait for a defined completion point before counting effects.

Use teardown hooks or scoped resources for cleanup, including partial setup, assertion failure, cancellation and timeout. Verify restoration. Never weaken assertions, hide a failure with a retry or disable a failing case.

## 4. Execute and diagnose

Run new or changed cases first, then the affected integration suite when safe. Check exit status, discovery, counts, skips and cleanup each time. Zero selected tests provide no passing evidence. For a regression, seek a failing baseline on an isolated prior revision when feasible. Preserve the working checkout and report missing baseline evidence.

Classify failures using observations. Repair test or fixture mistakes and rerun. For a suspected product defect, return expected versus observed behavior and the smallest reproducer. Separate infrastructure and authorization blockers from code failures. Record intermittent results even after a pass. Investigate order dependence in isolation and together. Stop dependent work on cleanup or isolation failure. Keep uncertain causes open.

Required local checks must pass locally. Never defer a known failure. For permitted CI-only runs, follow the execution guide and report pending status until revision-specific evidence exists.

## 5. Return evidence

Report to integration-test-generator, structured-testing or the developer. Include revision or working changes, files, criteria, coverage decisions, real and simulated participants, fixtures, variant, runtime, commands, discovered counts, outcomes, cleanup and remaining risks. Separate passed, failed, skipped, pending CI, blocked and unverified cases. Avoid double-counting focused reruns. Redact sensitive details.

Leave full validation, readiness, commits, pushes and tracker changes to the coordinating workflow or developer. Step 6 owns draft pull requests and live CI monitoring.
