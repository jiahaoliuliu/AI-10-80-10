---
name: ui-test-generator
description: Create, extend, update, review or stabilize automated black-box UI tests for observable user behavior on any platform. Use independently or with structured-testing for changed journeys, accessibility, visual regressions and flaky interactions. Leave isolated business rules and component contracts to lower test layers.
---

# Generate focused UI tests

For Android UI tests on Robolectric or instrumentation, use android-ui-test-generator when available. Share the selected journeys, execution preferences and device constraints. Reuse its evidence without repeating runs.

## Select a user contract

Read the request, approved requirements, changed paths, repository guidance, maintained examples, fixtures, runner and CI configuration. Use supplied unit and integration reports when available. Map each criterion to its user action, observable result, existing evidence and remaining gap. Ask only about unresolved choices that affect correctness or safety.

Report no applicable UI for headless changes and avoid duplicating covered scenarios. Prioritize critical harm and core journeys, then recovery, secondary paths and cosmetic risks. Keep combinations of business inputs at lower layers. Use a real UI with controlled external dependencies by default. Choose full end-to-end execution only for a required system journey in an authorized test environment.

Create a missing suite, extend existing cases, update expectations only for approved changes, or review and stabilize existing tests. Discover project conventions rather than prescribing a framework. Do not install tools, change builds, edit production code or introduce dependencies without approval.

## Author and review

Read [design and isolation](references/design-and-isolation.md) for scenario design. Give every new or modified test three explicit, nonempty sections in order using local comments or named blocks.

1. **Arrange** an independent starting state using external inputs and establish observable readiness.
2. **Act** through the UI on one logical user objective. Perform irreversible actions once.
3. **Assert** the exact observable outcome with a check that fails on mismatch.

Apply the same black-box boundary to every helper. Prefer independently testable scenarios over replaying unrelated flows. Keep separate genuine failures visible. Check relevant state changes, Boolean gates, accessibility and display configurations.

## Execute and diagnose

Follow [execution and stability](references/execution-and-stability.md) for local and CI checks. Local UI execution is optional unless requested, selected or required. A selected run must pass. Confirm actual CI selection before deferring eligible tests. Never call pending execution a pass.

Use [debugging and review](references/debugging-and-review.md) for failures and flaky tests. Correct test defects, verify cleanup on every exit and preserve evidence of unresolved failures. Leave product corrections and delivery to the developer or structured-testing.

## Return evidence

Report revision or working changes, scenarios and criteria, files, real versus controlled dependencies, environment, commands, discovery, first attempts, retries and final counts per run. Distinguish passed, failed, skipped, pending CI, blocked, unverified and inapplicable cases. Include cleanup status, instability, redacted artifact locations, coverage limits and next steps. Separate observed facts from suspected causes. Never commit, push, publish artifacts, edit trackers or change PRs independently.
