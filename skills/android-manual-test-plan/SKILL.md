---
name: android-manual-test-plan
description: Plan Android checks that require human observation after automation. Use independently or with manual-test-plan for device selection, TalkBack usability, physical feedback and assisted sessions on authorized Android targets. Route repeatable UI assertions to automated tests.
---

# Android manual validation

## Select the mode

Default to planning only. Use supplied reports and project files without connecting to a device. Accept a standalone task or a scoped handoff from manual-test-plan. Return the assessment directly to the caller without invoking the parent again.

For explicitly requested assistance, prepare the authorized test environment, guide the participant, collect approved evidence and restore test-owned state. A planning request alone never authorizes device operations.

## Find the human question

Compare approved criteria and newly identified risks with the changed Android surfaces, Gradle module, product flavor, build type, supported SDK range, feature gates and test evidence. Match results to the tested revision, build and configuration. Separate observed results from assumptions. Ask only for missing details that affect the assessment.

- Keep passing evidence. Track skipped, pending, failed, stale and blocked automated checks separately with next actions. A manual pass cannot override an automated failure.
- Route logic to unit tests, storage or transport to integration tests and observable UI interactions to instrumentation. Consider existing Compose, Espresso, accessibility, screenshot and performance checks. Rotation, process recreation and permissions do not automatically require a human.
- Split mixed outcomes. For example, automate the presence of a TalkBack label and ask a participant whether the announcement explains recovery. Treat a newly discovered usability risk separately from an approved requirement.
- If only automated work remains, return zero manual scenarios and the outstanding work. When everything is verified and no human check remains, return **No additional manual testing required**. Keep mandatory sign-offs separate.

## Choose a minimal Android setup

Select the smallest configuration that exposes each remaining risk. Include the relevant variant, API level, form factor, locale, font scale, input method, accessibility service or OEM behavior only when it affects the outcome. Explain each additional target. Prefer isolated emulators for reproducible UI conditions. Require suitable hardware for physical sensations such as vibration or hinge ergonomics. An emulator can demonstrate a fold layout without establishing physical comfort.

## Prepare independent scenarios

Reuse existing identifiers. For each human question provide an MT identifier, criterion or risk, reason automation is insufficient, priority (P0 critical harm through P3 cosmetic), mandatory status from project rules and execution status. Priority alone never sets a release gate.

1. **Arrange** an independent synthetic account, approved build, device configuration and controlled inputs. Name prerequisites and register restoration before each change.
2. **Act** through numbered steps for one user goal. Avoid leading the participant or revealing expected feedback.
3. **Assert** specify which observation supports or contradicts the expected outcome. Keep ambiguous responses open for clarification.
4. **Evidence** record the participant's observation, revision and relevant configuration. Prefer short sanitized notes over recordings.
5. **Cleanup** release fixtures, restore original settings and remove only data created for this scenario. Verify restoration even after failure or cancellation.

## Assist when requested

Use existing project tooling. If device inspection is authorized and ADB is available, use `adb devices -l` to identify eligible targets. Never guess between devices. Confirm the selected device is authorized, online and matches the intended build and package. Scope every device command to that target with `adb -s <serial>`. Keep serials out of shared reports. If unavailable, supply manual setup instructions and mark dependent execution blocked.

Use reversible, test-scoped fixtures for latency or errors. Avoid device-wide changes when an app fixture suffices. Obtain specific consent for installing a build, changing settings or capturing screen, audio or logs. Never wipe a device, clear unrelated app data, operate on production accounts or enable accessibility services without permission. If the device disconnects, stop and identify outstanding cleanup. Verify target identity before resuming.

Pause for the participant's actual observation. Never infer subjective success from an automated assertion, a screenshot or a successful command. If the session ends early, restore state and keep unfinished cases pending or blocked.

## Return evidence

Report revision, target rationale, automation gaps, manual count, results and cleanup status. Start cases Pending or Blocked. Mark Passed or Failed only from human evidence for that case and configuration. Keep unfinished or failed items unchecked. Preserve valid results on resume and recheck affected cases after changes. Flag earlier gates and mandatory Step 8 checks. Return findings to the caller. Leave readiness, publication, PRs and CI monitoring to their respective workflow steps.
