---
name: structured-testing
description: "Validate a completed implementation against agreed behavior. Use for Step 5, filling automated coverage gaps, running local checks and preparing an authorized draft pull request. Supports standalone validation and resuming interrupted testing. Exclude planning, routine per-increment checks, formal review and merging."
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

## 3. Fill gaps in small groups

Extend existing tests before adding new ones. Use deterministic inputs, isolated data, controllable dependencies and cleanup. Prefer test environments. Never use real transactions, production configuration changes, real notifications or sensitive records as routine fixtures. Obtain specific approval before sensitive operations. Redact logs, screenshots and reports.

Run focused checks for each coherent group. For UI tests deferred to CI, verify compilation or discovery where supported and record execution as pending. Do not silently drop skipped, disabled or undiscovered tests. Preserve assertions unless an intentional contract change justifies an update. Never weaken a test to get a pass.

When authorized, inspect and commit each verified group or correction with a descriptive message and push to the verified task branch. Isolate intended changes, verify identity, remote, outgoing commits and branch protection, then confirm the remote tip. Never force-push, bypass hooks or include unrelated edits. Reconcile uncertain results before retrying. Continue permitted local work if delivery is blocked.

## 4. Validate the final revision locally

Resolve local execution of new UI tests from the current instruction, then the configured preference. With no preference, ask once when new UI tests exist. Offer Always, Never or Ask for future runs. Persist only by request. Continue independent checks while awaiting the choice. Required project checks always apply.

- Build or compile where applicable. Run the full local unit suite across the project and every mandatory local check, including applicable static analysis, lint and required integration suites.
- Run new UI tests locally when selected or required. A selected run must pass. If deferred, confirm the applicable CI job actually selects those tests. If no runner covers them, resolve the gap before declaring readiness.
- Record commands, configuration, revision, counts and observed results. Missing prerequisites, an unexpected zero-test run, unresolved required skips or an unavailable required suite cannot count as success. Confirm genuine non-applicability from project evidence.
- After any relevant correction or revision change, repeat affected checks and the final local gate. Match the tested tree to the intended pushed revision. Local-only results must be identified as such.

## 5. Recover from failures

Reproduce the failure, compare with baseline and classify it before editing.

- Fix implementation defects within scope. Add regression protection and check it against the failure where feasible.
- Correct a faulty test only with evidence from the agreed contract. Preserve failure detection.
- Investigate pre-existing failures and flaky tests separately. A passing retry alone does not establish reliability. Unresolved mandatory failures prevent a draft.
- Recover safe environment issues, request missing access through approved channels and offer a precise fallback. Ask about ambiguous behavior. Return scope changes to planning for approval.

Default to three unsuccessful recovery attempts per distinct failure across resumes. Record each hypothesis, correction and outcome. Stop earlier when there is no new evidence or a decision is needed. Never retry a destructive action blindly. After a fix, return to sections 3 and 4.

## 6. Report evidence and remaining gaps

Provide a report even when blocked. Include the tested revision, environment, commits and push status, checks by suite, failures, corrections and next action. Separate passed, failed, skipped, pending and blocked results. Avoid counting the same execution twice.

```text
Criterion | Expected behavior | Test or evidence | Observed result | Remaining validation
```

Assess manual validation last. Use manual-test-plan when available, passing the criteria, revision, automated evidence and unresolved risks. Route feasible automation back to the appropriate test layer without repeating unchanged requests. If the planner is unavailable, apply the same assessment directly. An empty manual checklist does not establish readiness. Generate manual instructions only for residual gaps that automation cannot reliably cover. Include prerequisites, steps, expected result and cleanup. Pending CI tests are still automated. Never substitute manual evidence for a failed mandatory check.

## 7. Create or reuse one draft

Require complete implementation, passing final local checks, a resolved UI choice when relevant, a verified pushed revision and authorization. Honor a testing-only request by stopping with the report. If permission is missing, provide copyable PR content and identify the remaining action.

Verify repository, head and base. Look up existing PRs before creation and after ambiguous responses. Reuse a matching draft and preserve human edits. If the PR is ready, closed, merged or ambiguous, stop and report its state. Never duplicate it or change readiness automatically.

Include issue reference, motivation, changes, criterion coverage, test results, pending jobs, known gaps, relevant approved visual evidence, toggle defaults and rollback. Use a compatible draft helper when available or the authorized hosting integration. Verify URL, draft status, base and exact head after writing.

## 8. Check CI and hand off

Inspect required jobs for the current PR head. Report run links and states. Confirm deferred UI coverage is scheduled. Investigate missing triggers, stale runs and unexpected skips. Never claim CI passed from an earlier revision. Route known failures through section 5, refresh evidence and update the same draft after authorized corrections.

Use one outcome for the requested scope.

- **Ready for structured review** — Local validation passed, the draft is verified and applicable CI is running, queued or successful. Step 6 may overlap pending CI. Step 7 requires all mandatory CI checks to pass on the current head.
- **Blocked** — Missing input, prerequisites, required evidence, authorization or delivery. State the exact resume point.
- **Failed** — A required failure remains after recovery. Include the failing check and evidence.

For explicitly limited work, report only the requested results and remaining workflow steps. Do not label a local-only run ready for review.

Optionally update the existing task note with revision, coverage, corrections, gaps, draft URL and CI status. Follow the current instruction or testing-note preference. Otherwise ask once, provide the report regardless and skip writing without consent. Preserve existing content, avoid duplicates and verify the update. Never mark the issue done, request formal review, merge or deploy.
