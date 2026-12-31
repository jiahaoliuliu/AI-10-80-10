---
name: integration-test-generator
description: Create, extend or update automated integration tests for interactions between components, such as persistence, API contracts, messaging and module wiring. Use independently or from structured-testing when a change crosses a boundary. Route isolated logic to unit tests and complete user journeys to UI or end-to-end testing.
---

# Generate focused integration tests

For Android boundaries, use android-integration-test-generator when available. Pass the contract, existing evidence, module, variant and execution constraints. Reuse its tests and results. If absent, follow the workflow below using the project's own harness.

## 1. Identify the smallest useful boundary

Resolve the requested change from supplied targets, requirements, approved plan or diff. Read repository guidance, existing tests, build configuration, schemas, fixtures and CI definitions. Discover the local framework and commands without assuming a language, runtime, hosting service or environment. Work from available local evidence if integrations are unavailable.

Use the unit-test-generator report when supplied. Trace where its doubles replace real collaborators. For each changed interaction, identify the two sides, the agreed contract, the observable outcome, existing coverage and residual risk. Distinguish an existing assertion from verified execution. Clarify contradictory requirements while continuing independent work.

Create a suite for an uncovered boundary, extend the closest existing suite for gaps, or update expectations for an approved contract change. Reuse regression cases. Skip duplicate unit permutations and unaffected paths. Return existing evidence if no gap remains. Delegate specialized SDK scenarios, full journeys and manual assessment to their respective workflows.

## 2. Choose a faithful, safe environment

Keep the participants in the claimed interaction real. Substitute unrelated services at the edges. For persistence, use the actual repository, driver and an isolated compatible database. For client serialization, send a real request to a controlled server and inspect the wire format. A stubbed response establishes client behavior against a fixture only. Verify provider compatibility separately using provider evidence or existing contract tests.

Prefer existing isolated local infrastructure, then disposable instances, emulators or controlled servers, then dedicated sandboxes and finally authorized shared test environments. Choose fidelity over convenience. Check engine versions, transaction semantics, migrations and broker behavior when relevant. An in-memory substitute may hide the failure. If no suitable environment exists, report the gap.

Before setup, verify the destination, credentials scope, isolation and cleanup strategy. Use synthetic data and nonproduction identities. Avoid production, real payments, notifications and customer data. Require explicit permission before consequential external actions or shared changes. Never install tools, add dependencies or alter build configuration without approval. Use copyable setup instructions when blocked. Keep secrets out of fixtures, logs and reports.

## 3. Design independent cases

Choose representative success and failure paths from the contract. Consider payload types, missing fields, nullability, error representations, versions, migration compatibility, rollback, duplicate delivery, ordering, concurrency, timeout and recovery. Use existing contract infrastructure where available. For Boolean gates, check enabled, disabled, missing configuration, rollback and re-enablement when relevant. Observe unintended writes or calls on disabled paths. Leave cohort assignment to the server.

Give each test one diagnostic purpose. Use unique records, namespaces, ports and queues where needed. Avoid order dependencies, mutable shared fixtures and unrelated startup paths. Support parallel runs. Register cleanup immediately after each allocation, including partial setup and failed assertions. Remove only resources owned by this case. Restore configuration and verify cleanup. Use rollback only when it preserves the behavior under test. To prove commit visibility, read through a separate connection outside the writer transaction.

Require three explicit, nonempty sections in order in every new or modified test, including parameterized cases. Use local comment syntax or named blocks.

1. **Arrange** — prepare isolated resources, known inputs, the real collaborators and independently derived expected values.
2. **Act** — perform one logical interaction through the public entry point. For retry or idempotency, treat the required sequence as one scenario.
3. **Assert** — inspect the resulting state, request, event or error through an independent observation point. Assert the exact relevant contract. Use several assertions only for the same outcome.

Prefer observable completion signals with bounded deadlines. Avoid arbitrary sleeps and blind retries. For absence checks, wait for a defined completion point before inspecting effects. Record intermittent failures even if subsequent attempts pass. Preserve genuine failures across distinct contracts.

## 4. Execute and diagnose

Check prerequisites and test discovery. Run new or changed cases first, then the affected integration suite. Verify exit codes, discovered counts, skips and cleanup after each run. Investigate order dependence by running suspect cases separately and together. Recheck after corrections. Never treat zero discovered cases as a pass.

- Correct faulty fixtures or tests, preserving meaningful assertions. Never disable a failure or change the contract to force a pass.
- For suspected production defects, return expected versus observed behavior and the smallest reproducer. Leave production fixes to the parent or developer.
- Separate infrastructure outages, permission issues and cleanup failures from product defects. Preserve uncertain classifications for timeouts or intermittent failures until evidence identifies the cause. Stop dependent work if isolation is compromised.
- Mandatory local checks must pass locally. Report failed or unavailable mandatory runs as blockers. Never defer a known failure to CI. For eligible CI-only cases, confirm the applicable job, triggers, selection filters and services cover these tests. Compile or check discovery locally where possible. Record pending CI until results for the tested revision are available. Missing execution coverage is a gap.

## 5. Return evidence

Report revision or working changes, mode, affected files, criteria, boundaries, real and simulated participants, test data isolation, cases added or updated, commands, results per run, cleanup, blockers and next steps. Separate passed, failed, skipped, pending CI, blocked and unverified outcomes. Avoid counting focused cases twice. Redact sensitive details.

Return the report to structured-testing or the developer. Leave complete validation, readiness decisions, commits, pushes and tracker changes to them. Leave draft PRs and CI monitoring to Step 6. Do not publish or edit shared systems independently.
