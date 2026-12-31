---
name: manual-test-plan
description: Assess remaining validation gaps after automated testing and prepare a concise manual checklist or detailed QA scenarios only for behavior requiring human judgment or observation. Use independently for a change, issue or PR, or at the end of structured-testing. Return an empty plan when justified.
---

# Plan only the remaining human checks

## 1. Establish scope and evidence

Use the supplied target, acceptance criteria, approved plan, actual changes and plausible affected workflows. Include mandatory project checks and known risks. Work locally from available evidence. No particular platform, tracker, runner, service or companion skill is required.

Use reports from structured-testing, unit-test-generator, integration-test-generator, ui-test-generator and any platform-specific companions when available. Inspect relevant assertions, CI jobs, screenshots, accessibility reports and performance measurements. Match evidence to the revision, environment and configuration. Separate implemented coverage from observed results. Treat stale runs, unsupported claims and unknown execution as unverified. A mock proves only the interaction it observes.

If scope is ambiguous, ask for the smallest missing detail. Continue with independent criteria. When evidence is insufficient, report the assessment as incomplete and identify what would resolve it. Never infer a clean result or a human testing requirement from missing access.

## 2. Classify each observable outcome

Split mixed criteria into objective checks and any remaining judgment. Track the criterion or risk, expected outcome, evidence, status and next action.

| Finding | Action |
|---|---|
| Automated and passed | Retain evidence and omit duplicate work. |
| Automated and pending CI | Verify the relevant job selects the case. Track the result separately. |
| Automated and failed | Return the failure for diagnosis. A manual pass cannot override it. |
| Missing but reliably automatable | Recommend the narrowest automated check. |
| Blocked, skipped or undiscovered | Identify the prerequisite or execution gap. Preserve mandatory blockers. |
| Partially covered | Reclassify just the uncovered portion. |
| Human judgment or observation required | Explain the limitation and plan only the residual check. |
| Not applicable | Record why the behavior is outside the change. |

Route logic to unit tests, component contracts to integration tests and visible interactions to UI tests. Consider specialized automation for visual baselines, timing, accessibility, hardware and configuration. Route through structured-testing when available. Otherwise return copyable recommendations. Deduplicate by criterion and outcome. Do not send an unchanged gap back through the same workflow repeatedly.

For affected Boolean gates, consider enabled, disabled, missing configuration, rollback and re-enablement. Reuse earlier results and retain only meaningful human-observable differences. Leave cohort assignment to the server.

## 3. Decide whether to generate a plan

- If evidence establishes that all relevant outcomes are covered and no human check remains, return **No additional manual testing required**. Generate zero scenarios.
- If only automated work remains, return zero manual scenarios and list outstanding checks, owners or blockers. Make the incomplete validation explicit.
- If a human must evaluate an outcome, state why available automation cannot establish it. Examples include perceived transitions, clarity of instructions, assistive technology usability or physical comfort. Apply this reasoning to any interface or operational workflow.
- Preserve explicit mandatory human sign-offs as separate requirements, including their source. Do not invent extra tests for administrative approval.

## 4. Write independent scenarios

For Android-specific human checks, use android-manual-test-plan when available. Pass relevant risks, automation evidence, device constraints and existing IDs. Default to planning only and preserve the original authorization limits. Merge returned checks by outcome without duplicates. If unavailable, continue with the generic workflow.

Use concise mode by default. Give one compact Markdown checklist item per human check, with short supporting instructions. Use detailed mode on request or for complex handoffs. Keep the same essential fields in both modes.

1. Assign a stable MT identifier, descriptive title, criterion or risk, priority, mandatory status when known, execution status and reason human input is necessary.
2. **Arrange** — specify authorized environment, prerequisites, synthetic data, starting state and approved setup links or commands when known.
3. **Act** — number the minimum operations for one objective. Never require another scenario to run first.
4. **Assert** — describe what the tester should observe, what indicates failure and which judgment to record.
5. **Evidence** — request the minimum useful observation, environment and revision. Request a sanitized artifact only when useful.
6. **Cleanup** — restore owned state and remove temporary data even after failure. State explicitly if no reset is needed.

Prioritize P0 critical harm, P1 core journeys, P2 secondary risks and P3 cosmetic details. Include justified lower priorities and every mandatory uncovered criterion. Do not equate priority with release policy. Group common setup by reference while preserving independent execution. Suggest safe automated preparation and cleanup when available.

## 5. Return the assessment

New scenarios start Pending or Blocked when prerequisites are missing. Record Passed or Failed only from actual execution evidence. Subjective judgments require a human observation. Mark Not applicable only with a reason. Keep pending, failed and blocked items unchecked. Preserve valid prior results and reassess affected checks after changes.

Return scope, automation gaps, manual count, any checklist and next actions. Keep the Markdown suitable for a draft PR. Identify repeatable portions worth automating in future and the judgment that would remain. Pending manual checks normally accompany the draft unless an explicit earlier gate applies. Flag mandatory outstanding checks for Step 8 readiness. Leave all readiness and delivery decisions to the parent or developer.

Plan only. Never change code, environments, feature settings, test data, tickets, notes, PRs or Git state. Do not publish evidence or run consequential operations. Exclude credentials, private links, personal records and sensitive artifacts. Identify missing prerequisites without fabricating values.
