---
name: android-ui-test-generator
description: Generate, review and stabilize Android UI tests for Compose, Views and mixed screens on the local JVM with Robolectric or through Android instrumentation. Use with ui-test-generator or independently for device selection, synchronization, release variant checks and emulator diagnosis.
---

# Android UI test generator

Use the shared ui-test-generator workflow when available. Scope this guidance to Android user interactions. Instrumented database tests and benchmarks remain separate. Classify by what the test verifies. Clicking a control and checking the rendered result is UI coverage even in src/test or a Gradle UnitTest task. A reducer test stays unit coverage and a repository plus database test stays integration coverage, regardless of runner.

## Select the runtime before generating tests

Read [runtime selection](references/runtime-selection.md). Inspect the module, variants, source sets, dependencies, Android resource settings, SDKs, runners, test rules, maintained cases and CI filters. Reuse project conventions. Prefer existing local Robolectric support for faithful Compose, Espresso or mixed-screen interactions. Use instrumentation for missing support, unreliable simulation or required platform evidence. Choose a suitable emulator first and a physical device for hardware-specific behavior. Respect explicit project requirements and execution limits.

Keep one test per behavior unless a second runtime addresses a distinct risk or required matrix entry. Record that reason. Never add Robolectric or change dependencies, Gradle configuration or production code without explicit authorization. If no suitable route is available, explain the gap and propose the smallest change.

## Write one user scenario

Use three explicit sections in each new or modified test.

- **Arrange** a fresh simulated application or an authorized isolated device, synthetic session and controlled responses. Check API, variant, permissions and locale. Check the serial only for instrumentation. Set fixtures after the harness is ready but before the activity or interaction consumes them. Use controlled launch when startup requests matter.
- **Act** through Compose semantics, Espresso view actions or existing system UI tooling for OS surfaces. Use the correct owner for mixed screens. Reuse stable roles, accessible labels, resource IDs or test tags. Perform the intended action once.
- **Assert** an exact visible outcome with a throwing assertion. Confirm the relevant content resolved before asserting absence. Do not query ViewModels, repositories, private storage or lifecycle identities through helpers.

Prefer visible readiness. Compose idleness, Espresso idleness and completed HTTP requests do not guarantee downstream rendering. For existing idling resources, register before the action, track only completion, finish from the owning callback and unregister in cleanup. Avoid fixed sleeps and repeated taps. Release controlled responses and settle work before closing activities and resetting servers. Close scenarios and restore test-owned overrides, including changed shadows or device settings. Never wipe a personal device.

## Verify and report

Discover actual Gradle tasks and runner filters for the chosen runtime. Verify expected test identities and inspect skips, failures and empty reports. Compile or verify discovery where supported. If local execution is selected or required, run focused methods and the affected class without automatic retries. A failed local run stays failed. Otherwise confirm the CI trigger, job, filters, variant and matching JVM SDK or device before recording pending execution. If shrinking or reflection affects fixtures, check constructor callers and the matching minified artifacts where relevant. Report unavailable variants as gaps.

Separate runner, transport, permission and emulator failures from application failures. Reproduce environmental problems on a clean disposable device where practical. For suspected ordering issues run the sequence together. For confirmed flakes target 30–50 independent retry-free attempts when practical. Preserve first failures. Never disable tests or update visual baselines to force success.

Report UI behavior, commands, build variant, actual runtime (Robolectric JVM, emulator or physical device), SDK/API, counts, cleanup, limitations and sanitized evidence. Keep focused reruns separate from suite totals. Return per-case results and device-only gaps to the parent. Keep production changes, build edits, Git actions and CI or PR updates outside this skill.

## Focused guidance

Read [screen interaction](references/screen-interaction.md) when choosing selectors and synchronization. For device runs use [instrumentation diagnosis](references/instrumentation.md) for variant discovery, runner errors and evidence. Keep one independent user objective per scenario. Reuse earlier unit and integration evidence. Do not duplicate business input permutations.

For changed feature gates, cover the visible enabled, disabled and fallback states where they differ. Check rollback and re-enablement when state can persist. Use controlled external inputs and leave experiment assignment to the server. Prefer synthetic accounts. Avoid real transactions, notifications and production data.
