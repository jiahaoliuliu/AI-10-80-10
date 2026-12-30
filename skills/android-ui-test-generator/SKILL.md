---
name: android-ui-test-generator
description: Apply Android-specific instrumentation guidance to UI test generation, review and stabilization for Compose, Views and mixed screens. Use with ui-test-generator or independently for device selection, synchronization, release variant checks and emulator diagnosis.
---

# Android UI test generator

Use the shared ui-test-generator workflow when available. Scope this guidance to Android user interactions. Instrumented database tests and benchmarks remain separate. Read module guidance, Gradle variants, test source sets, runner, test rules, device matrix and CI jobs. Reuse the project's instrumentation framework and assertion conventions independently of local JVM unit test conventions.

## Write one user scenario

Use three explicit sections in each new or modified test.

- **Arrange** an authorized isolated emulator or test device, synthetic session and controlled responses. Check the target serial, API, variant, permissions and locale. Set fixtures after the harness is ready but before the activity or interaction consumes them. Use controlled launch when startup requests matter.
- **Act** through Compose semantics, Espresso view actions or existing system UI tooling for OS surfaces. Use the correct owner for mixed screens. Reuse stable roles, accessible labels, resource IDs or test tags. Perform the intended action once.
- **Assert** an exact visible outcome with a throwing assertion. Confirm the relevant content resolved before asserting absence. Do not query ViewModels, repositories, private storage or lifecycle identities through helpers.

Prefer visible readiness. Compose idleness, Espresso idleness and completed HTTP requests do not guarantee downstream rendering. For existing idling resources, register before the action, track only completion, finish from the owning callback and unregister in cleanup. Avoid fixed sleeps and repeated taps. Release controlled responses and settle work before closing activities and resetting servers. Restore only test-owned device state. Never wipe a personal device.

## Verify and report

Discover actual Gradle tasks and runner filters. Compile or verify discovery where supported. If local execution is selected or required, run focused methods and the affected class without automatic retries. A failed local run stays failed. Otherwise confirm CI job selection, device and variant before recording pending execution. If shrinking or reflection affects fixtures, check constructor callers and the matching minified artifacts where relevant. Report unavailable variants as gaps.

Separate runner, transport, permission and emulator failures from application failures. Reproduce environmental problems on a clean disposable device where practical. For suspected ordering issues run the sequence together. For confirmed flakes target 30–50 independent retry-free attempts when practical. Preserve first failures. Never disable tests or update visual baselines to force success.

Report commands, build variant, API, device type, counts, cleanup, limitations and sanitized evidence. Keep production changes, build edits, Git actions and CI or PR updates outside this skill.

## Focused guidance

Read [screen interaction](references/screen-interaction.md) when choosing selectors and synchronization. Use [instrumentation diagnosis](references/instrumentation.md) for variant discovery, runner errors and evidence. Keep one independent user objective per scenario. Reuse earlier unit and integration evidence. Do not duplicate business input permutations.

For changed feature gates, cover the visible enabled, disabled and fallback states where they differ. Check rollback and re-enablement when state can persist. Use controlled external inputs and leave experiment assignment to the server. Prefer synthetic accounts. Avoid real transactions, notifications and production data.
