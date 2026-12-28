---
name: structured-implementation
description: "Execute or resume an approved implementation plan in small, verified changes. Use when the developer requests implementation after planning. Commit and push each verified increment, then open a draft PR at task completion. Exclude planning-only and review-only requests."
---

# Work on the task

Implement the agreed behavior in the target workspace. Keep a working checklist in the conversation. Separate what changed from what was verified.

## 1. Confirm the plan and the request to start

Use the latest explicitly approved plan from the conversation, supplied document or authorized task note. Accept an equivalent plan without requiring a particular planning skill, tracker or file format. Carry forward version, constraints, exclusions, decisions, dependencies, task IDs, acceptance criteria, checks and recovery strategy.

Require both approval of that plan and an instruction to start or resume. A single message can express both. Approval alone, a ticket status or a note marked approved does not start work. If versions conflict, identify the material difference and ask which approved version to use before editing. If no approved plan exists, offer structured-planning.

## 2. Verify the starting point

Check applicable instructions, project conventions, ownership guidance, workspace and expected base. In Git, inspect the branch, current revision, status and relevant staged and unstaged changes. Stop on a workspace mismatch. Preserve unrelated work and resolve overlapping edits before changing them. Do not reset, stash or switch branches automatically.

Use the project's documented commands to establish a focused baseline where practical. Record pre-existing failures and missing prerequisites. On resume, compare the checklist with actual code, tests and current changes. Reuse completed work, rerun stale checks and start at the first unmet dependency.

### Delivery defaults

When authorized to implement with this workflow, commit and push each small verified change to the task branch and create one draft PR at completion. Do not present a delivery menu or ask again for actions already authorized. Honor narrower instructions such as “no commits”, “local commits only” or “no PR”, and any applicable repository approval requirements. If authorization is missing, ask once for the missing scope and continue permitted work.

Verify the intended repository, push remote, task branch, PR base and configured commit identity before delivery. Use the approved workspace and repository conventions. Never push directly to the base or a protected branch. Check the outgoing history for unrelated commits and the remote for divergence. If the destination is ambiguous or unsafe, pause delivery and explain why.

## 3. Choose the next task

Select the smallest unblocked task in the agreed order. Identify its criterion or engineering requirement, target paths and expected result. Read the applicable specialist skills available for this task. If none fit, use nearby implementations and documented conventions. If a mandatory procedure is unavailable, report the gap. A specialist cannot expand the approved scope or authorize external actions.

If Android scaffolding is needed, use `android-feature-scaffolder` when available or follow nearby Android patterns. Keep new entry points unreachable until guarded. Check for new features independently of platform and scaffolding needs.

Every new feature requires a server-resolved Boolean toggle. Use `feature-toggle-implementer` when available. Otherwise follow the project's toggle conventions directly. Reuse a compatible gate across increments of the same feature. A behavior-preserving refactor or a fix restoring agreed behavior needs no new key. If no provider exists or the plan conflicts with this requirement, follow section 6 before exposing the feature.

## 4. Implement one increment

For a bug, reproduce the failure with a focused regression test when feasible. Confirm it fails for the expected reason. For new behavior, define observable examples before editing. Make the smallest coherent change, including automated tests and related wiring. Use the existing test framework and choose the narrowest level that can detect the failure. Use unit tests for logic, integration tests for component boundaries, automated UI tests for interactions and navigation, and screenshot tests for stable visual expectations. Combine levels only when they catch distinct risks. Preserve public contracts, project patterns and existing edits. Avoid unrelated cleanup.

For a new feature, default to off without a valid decision. Preserve the previous flow when disabled. Guard all entry points, including deep links and background work, before side effects begin. Keep targeting and experiment assignment on the server.

### Localization

Apply this check to each increment, including changes made by specialists. Review titles, actions, errors, empty states, notifications and accessibility labels. Exclude technical identifiers, logs and user content. Preserve existing translations during metadata-only edits. If no localization system exists, follow local conventions and raise any proposed infrastructure change under section 6. Record unresolved resource dependencies in the handoff. A translation request alone does not make a resource available.

Trace new or changed visible and spoken text to the project's editable source. Reuse a key only when its meaning and usage match. Use the existing localization mechanism instead of hardcoded UI copy. Never edit generated translations directly. If the source is inaccessible, report the exact copy, context and integration gap. No separate translation repository or specialist is required.

Use complete messages with typed, reorderable placeholders and locale-specific plural rules. Format dates, numbers and currencies with project locale utilities, preserving underlying values and units. Run applicable resource checks for missing defaults, fallback and argument mismatches. Check long text, larger fonts and right-to-left layouts for overflow. Report any unverified checks.

## 5. Check the increment

Run the narrowest meaningful tests, compile checks or static analysis for the affected paths. Record the command, outcome and relevant evidence. An expected failing regression test can precede its fix. After the fix, rerun it. For an unexpected failure, compare against the baseline, diagnose the cause and retry after a targeted correction. Never weaken a check to obtain a pass.

For each affected feature gate, automate and run checks with a controllable provider. Verify that true enables the feature, false blocks direct and background access, and an unavailable value without a valid cache uses the safe default. Switch from true to false and verify rollback at the next supported refresh without data loss. Treat any bypass or failed rollback as a blocker.

Track each task as pending, in progress, implemented but unverified, verified or blocked. Keep unverified dependencies visible. Continue independent work where safe. If a failure persists without new evidence, stop retrying and report the blocker.

## 6. Handle deviations

Resolve routine details locally when behavior, architecture and risk remain within the plan. For a changed requirement, incompatible contract, new dependency outside scope, irreversible migration or materially different design, pause affected work. Show the evidence, affected IDs, options, recommendation and revised checks. Use structured-planning if available. Preserve completed changes. Require approval of the revision and authorization to resume, then recheck the baseline. Otherwise proceed to delivery of the verified increment.

## 7. Commit and push each verified increment

Before selecting the next task, inspect the diff and stage only the intended paths or hunks. Check for secrets, unrelated work and pre-staged changes. Isolate the commit without disturbing the developer’s index. If safe isolation is impossible, pause and report the overlap.

Commit one coherent change with a descriptive message following local conventions. Keep a failing regression test with its fix so the pushed increment passes focused checks. Do not create empty commits for read-only steps. Never bypass hooks. Verify the commit contents, push that commit to the verified task branch and check the remote tip. Record the task ID, commit hash and push result. Repeat this cycle for later fixes discovered during review.

On retry, inspect local and remote history before acting. Reuse an existing commit, retry only missing pushes and stop delivery on divergence. Never force-push. If a check fails or a push is blocked, preserve work and report what remains local. Do not open the draft until all required increments are verified and pushed.

## 8. Review the diff and close automation gaps

Compare changes, including new files, with the baseline. Check scope, ownership, conventions and recovery risks. For each acceptance criterion and significant regression risk, identify the specific automated assertion that would catch a violation. Separate test coverage from execution status. A passing build or a coverage percentage alone cannot establish behavior.

When an assertion is missing, add or extend an automated test wherever feasible within scope. Reuse fixtures and prefer deterministic checks. Run focused tests, deliver verified test changes through section 7 and reassess coverage. If automation requires a material scope change, follow section 6. Do not silently drop required automation.

If an automated test exists but lacks a device, credentials or a CI environment, record the test, prerequisite and next run in Step 5 as pending. Do not duplicate it manually just because it has not run. Investigate failures under section 5. A manual pass cannot replace a failed required check.

## 9. Generate manual checks only for remaining gaps

Skip manual-test-plan and omit the manual test section entirely when automation covers the intended behavior. Otherwise identify exactly what remains unobservable, such as perceived animation smoothness or real assistive technology usability. Explain why reliable automation is impractical and how human observation resolves the gap.

Use manual-test-plan when available only for those gaps. Provide the affected criterion or risk, setup, minimum actions, expected observation and cleanup. Avoid repeating automated assertions. Mark each case pending until observed. If neither automation nor a human can verify the behavior, report the blocker instead of inventing a test. Leave comprehensive execution to Step 5.

## 10. Review the implementation summary

Reconcile the approved tasks with the full base-to-head diff, including commits already pushed. Check that the remote head matches the intended final revision. List acceptance evidence, outstanding Step 5 checks and any known risks. Pending device or wider CI checks may be documented in the draft. Missing implementation or failing required increment checks block draft creation. No additional confirmation is needed for routine authorized delivery.

## 11. Create one draft pull request

At task completion, find an existing PR for this repository, head and base before creating anything. Reuse a matching draft. Preserve human edits when refreshing its task summary. If a PR is already ready for review, closed, merged or ambiguous, report its state and do not duplicate or change its status automatically.

Use create-pull-request-description and create-pull-request when available, otherwise use the authorized hosting integration. Skip any commit or push already completed. Include the issue reference, motivation, changes, criterion coverage, automated results, pending checks, risks and rollback. Include manual steps only for gaps identified in section 9. Create the PR as a draft only. Verify its URL, draft status, base and head revision. After a timeout, look up the PR before retrying. If drafts are unavailable, return the prepared description and blocker instead of opening a ready PR.

## 12. Optional UI evidence

For visual changes, attach relevant, approved, sanitized screenshots or recordings when available. Use append-pr-images if available. Avoid duplicates. Report missing evidence for Step 5.

## 13. Optionally record progress

Honor the current instruction over an established implementation-progress preference. Saving the Step 3 plan does not authorize progress updates. Without a preference, ask once at handoff whether to update the existing task entry, use another existing note or skip. Provide the handoff even if there is no answer. Never access a note for writing until authorized.

Resolve the exact issue and entry, including the original date. Ask if ambiguous. Preserve the approved plan, user notes and status. Record only the progress delta by plan version and task ID, checks, commit hashes, verified PR link, blockers and next action. Skip duplicates, verify by reading back and reconcile uncertain writes before retrying. If unavailable, provide copyable text. Do not create a page, mark the issue done or include secrets.

## 14. Hand off and stop

Report the plan version and workspace, completed and remaining tasks, changed paths, deviations, rollback precautions and next action. Include a compact evidence map:

```text
Criterion | Task | Change | Check and observed result | Remaining validation
```

If work is incomplete, report partial progress and the precise resume point. Distinguish implemented changes awaiting validation from verified outcomes. Never claim readiness with unresolved blocking failures. Include commit hashes, push status, draft URL or delivery blocker and pending Step 5 tests. Leave the PR in draft. Do not request formal review, merge, delete branches, modify tickets or deploy.
