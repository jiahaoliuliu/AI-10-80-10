---
name: structured-testing
description: "Validate a completed implementation against agreed behavior. Use for Step 5, filling automated coverage gaps, running local checks and reporting evidence for the Step 6 handoff. Supports standalone validation and resuming interrupted testing. Exclude planning, routine per-increment checks, formal review and merging."
---

# Test the implementation

Turn acceptance criteria into evidence for the exact revision under test. Work autonomously within the approved scope. Respect narrower requests such as report only, local changes only or no PR. A testing request alone grants no permission to publish, modify shared environments or change requirements.

## 1. Establish the baseline

Read the Step 4 handoff when available. Otherwise reconstruct it from the request, issue, approved plan, repository instructions, commit history and full base-to-head diff including local changes. Use authorized integrations or supplied material. Carry over exclusions, feature decisions, existing results, known failures, rollback and delivery restrictions. Resolve contradictory requirements with the developer.

Confirm workspace, base, task branch, revision and staged, unstaged and untracked changes. Preserve unrelated work. If the implementation is incomplete, report the missing behavior to Step 4 and continue independent checks. On resume, reconcile evidence with actual files, test inputs, environment and revision. Recheck stale results.

## 2. Choose coverage from behavior

Discover documented build commands, test runners, fixtures, CI configuration, required jobs, available environments and optional specialist skills. Follow maintained local examples. Do not assume a platform, provider, branch name or test framework. For missing unit coverage, use unit-test-generator when available. For uncovered interactions, use integration-test-generator when available. For missing user-facing coverage, use ui-test-generator when available. Pass the expected behavior, affected targets, lower-level coverage gaps and local execution preferences. Review focused evidence and cleanup, then run the complete required suite. If a specialist is unavailable, use project tools directly. Never install tools automatically.

For each criterion, identify the observable outcome, regression risk, existing assertion, missing case, test level and execution environment. Include changed callers and neighboring flows. Distinguish an existing test from a passing run. Reuse Step 4 regression evidence when still valid. Never use it to skip the final local suite.

Prefer the narrowest reliable test. Use unit tests for logic, integration or contract tests for boundaries, UI or end-to-end tests for user journeys, and screenshot, accessibility or performance checks where the risk warrants them. Avoid duplicate coverage and assertions about private structure. Treat regression as a purpose across levels, not an extra count.

Exercise relevant failures, empty or malformed data, limits, retries, cancellation, ordering, concurrency, permission denial and recovery. For affected Boolean gates, cover enabled, disabled, unavailable configuration, identity or configuration changes, rollback and re-enablement. Verify entry points, side effects and data preservation. Use controlled decisions. Leave experiment assignment to the server.

### Track behavior and runtime separately

Classify each case by its assertion, independently of source directory, runner or task name. For Android UI work, pass the journey and execution constraints through ui-test-generator to android-ui-test-generator when available. Prefer an existing faithful Robolectric setup for local simulated UI. Use instrumentation when the platform behavior requires it. Never add dependencies or edit build configuration without authorization.

A Robolectric click and visible confirmation under testDebugUnitTest counts as UI. In that same task, a reducer check counts as unit and a real repository-to-database check as integration. Inspect per-case reports. Keep the task total separate from its breakdown and count each case once. If classification is uncertain, report unknowns instead of guessing from aggregate counts.

## 3. Fill gaps in small groups

Extend existing tests before adding new ones. Use deterministic inputs, isolated data, controllable dependencies and cleanup. Prefer test environments. Never use real transactions, production configuration changes, real notifications or sensitive records as routine fixtures. Obtain specific approval before sensitive operations. Redact logs, screenshots and reports.

Resolve the local UI policy in section 4 before running focused UI checks. Run focused checks for each coherent group. For UI tests deferred to CI, verify compilation or discovery where supported and record execution as pending. Do not silently drop skipped, disabled or undiscovered tests. Preserve assertions unless an intentional contract change justifies an update. Never weaken a test to get a pass.

When authorized, inspect and commit each verified group or correction with a descriptive message and push to the verified task branch. Isolate intended changes, verify identity, remote, outgoing commits and branch protection, then confirm the remote tip. Never force-push, bypass hooks or include unrelated edits. Reconcile uncertain results before retrying. Continue permitted local work if delivery is blocked.

## 4. Validate the final revision locally

Resolve local execution of new UI tests from the current instruction, then the configured preference. With no preference, ask once when new UI tests exist. Offer Always, Never or Ask for future runs. Persist only by request. Continue independent checks while awaiting the choice. Required project checks always apply. Distinguish mandatory bundled UI cases from optional additional runs. Explain when the required suite includes UI. Never silently filter a required task or launch extra UI runs against the developer’s preference. If an explicit prohibition conflicts with a mandatory task, report the conflict, run independent checks and block until resolved.

- Build or compile where applicable. Run the full local unit suite across the project and every mandatory local check, including applicable static analysis, lint and required integration suites.
- Run new UI tests locally when selected or required. A selected run must pass. Reuse matching final-suite evidence for the same case, revision, variant and runtime. Do not schedule an equivalent device run or mark it pending just because a JVM task produced the evidence. A simulated pass cannot satisfy a distinct device requirement. If deferred, verify from project configuration that the relevant trigger, job and test filters include those tests on the intended runtime and variant. An instrumentation-only job cannot establish selection of a JVM test. Record the job and cases as pending without querying live runs. If no runner covers them, resolve the gap before declaring readiness.
- Record commands, configuration, revision, counts and observed results. Missing prerequisites, an unexpected zero-test run, unresolved required skips or an unavailable required suite cannot count as success. Confirm genuine non-applicability from project evidence.
- After any relevant correction or revision change, repeat affected checks and the final local gate. Match the tested tree to the intended pushed revision. Local-only results must be identified as such.

## 5. Recover from failures

Reproduce the failure, compare with baseline and classify it before editing.

- Fix implementation defects within scope. Add regression protection and check it against the failure where feasible.
- Correct a faulty test only with evidence from the agreed contract. Preserve failure detection.
- Investigate pre-existing failures and flaky tests separately. A passing retry alone does not establish reliability. Unresolved mandatory failures block the handoff.
- Recover safe environment issues, request missing access through approved channels and offer a precise fallback. Ask about ambiguous behavior. Return scope changes to planning for approval.

Default to three unsuccessful recovery attempts per distinct failure across resumes. Record each hypothesis, correction and outcome. Stop earlier when there is no new evidence or a decision is needed. Never retry a destructive action blindly. After a fix, return to sections 3 and 4.

## 6. Report evidence and remaining gaps

Provide a report even when blocked. Include the tested revision, environment, commits and push status, checks by suite, failures, corrections and next action. Separate passed, failed, skipped, pending and blocked results. Avoid counting the same execution twice.

```text
Criterion | Expected behavior | Test and level | Runtime and variant | Observed result | Remaining validation
```

Assess manual validation last. Use manual-test-plan when available, passing the criteria, revision, automated evidence and unresolved risks. Route feasible automation back to the appropriate test layer without repeating unchanged requests. If the planner is unavailable, apply the same assessment directly. An empty manual checklist does not establish readiness. Generate manual instructions only for residual gaps that automation cannot reliably cover. Include prerequisites, steps, expected result and cleanup. Pending CI tests are still automated. Never substitute manual evidence for a failed mandatory check.

## 7. Hand off testing evidence and stop

For a focused or report-only request, describe the actual scope and any missing checks without claiming full validation. For a full run choose one outcome. Failed or blocked validation takes precedence over delivery status.

- **Failed** — A required failure remains after recovery. Include the failing check and evidence.
- **Blocked** — Implementation is incomplete, a decision or prerequisite is missing, a required check is unverified, deferred UI selection is uncertain or an earlier mandatory human check is outstanding. Identify the owner and resume point. Also block delivery if the remote diverged or a requested push could not be verified.
- **Local validation complete** — Required local checks passed but the request is local only or the tested work has not been published. Identify the exact local changes and remaining delivery steps.
- **Ready for Step 6** — Implementation and coverage assessment are complete, the request permits handoff, all required and selected local checks passed, any deferred UI cases have verified CI configuration and the tested changes match the verified remote tip. List remaining human checks and pending automated work separately. This status grants no permission to publish.

For the handoff include the issue and approved scope, base and task branch, tested revision and push evidence, criterion map, commands and results, deferred test names and job configuration, manual gaps and relevant toggle or rollback details. Carry forward authorization limits. If the tree or revision changes, invalidate stale evidence and repeat validation before handing off again.

Optionally update the existing task note with testing evidence and the next action. Follow the current instruction or testing-note preference. Otherwise ask once, provide the report regardless and skip writing without consent. Preserve existing content, avoid duplicates and verify the update.

Stop after the report and any approved note. Never create or update a PR, monitor CI, request review, close the issue, merge or deploy in Step 5. Step 6 owns authorized draft creation or reuse and live CI monitoring. If Step 6 returns a failure, reproduce it locally, apply the recovery rules and return fresh evidence without editing the draft.
