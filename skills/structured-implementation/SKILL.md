---
name: structured-implementation
description: "Execute or resume an approved implementation plan in small, verified changes. Use when the developer requests implementation after planning. Commit and push each verified increment, then hand off to Step 5 for automated testing. Exclude planning-only and review-only requests."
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

When authorized to implement with this workflow, commit and push each small verified change to the task branch. Stop at the testing handoff. Do not present a delivery menu or ask again for actions already authorized. Honor narrower instructions such as “no commits”, “local commits only” or “no PR”, and any applicable repository approval requirements. If authorization is missing, ask once for the missing scope and continue permitted work.

Verify the intended repository, push remote, task branch, base branch and configured commit identity before delivery. Use the approved workspace and repository conventions. Never push directly to the base or a protected branch. Check the outgoing history for unrelated commits and the remote for divergence. If the destination is ambiguous or unsafe, pause delivery and explain why.

## 3. Choose the next task

Select the smallest unblocked task in the agreed order. Identify its criterion or engineering requirement, target paths and expected result. Read the applicable specialist skills available for this task. If none fit, use nearby implementations and documented conventions. If a mandatory procedure is unavailable, report the gap. A specialist cannot expand the approved scope or authorize external actions.

If Android scaffolding is needed, use `android-feature-scaffolder` when available or follow nearby Android patterns. Keep new entry points unreachable until guarded. Check for new features independently of platform and scaffolding needs.

Every new feature requires a server-resolved Boolean toggle. Use `feature-toggle-implementer` when available. Otherwise follow the project's toggle conventions directly. Reuse a compatible gate across increments of the same feature. A behavior-preserving refactor or a fix restoring agreed behavior needs no new key. If no provider exists or the plan conflicts with this requirement, follow section 6 before exposing the feature.

## 4. Implement one increment

For routine changes, describe the observable outcome and implement the smallest coherent change. Keep checks lightweight while interfaces evolve. Avoid writing tests around temporary classes or intermediate APIs. Preserve existing behavior checks, public contracts and unrelated edits. Defer comprehensive coverage and full suites to Step 5. Follow explicit developer instructions and mandatory project checks throughout.

Write focused tests early in two cases.

- **Bug fixes.** When feasible, reproduce the bug with a regression test before editing. Confirm the expected failure, fix it and rerun the same test. If reproduction is unavailable, document why and what alternative evidence supports the fix.
- **High-risk changes.** Identify what must remain true before dependent work proceeds, such as preserving saved data during migration or blocking access when a gate is off. Reuse an existing assertion or add the smallest test that checks that behavior. Run it before committing. If the risk cannot be checked, block the affected increment.

For a new feature, default to off without a valid decision. Preserve the previous flow when disabled. Guard all entry points, including deep links and background work, before side effects begin. Keep targeting and experiment assignment on the server.

### Localization

Apply this check to each increment, including changes made by specialists. Review titles, actions, errors, empty states, notifications and accessibility labels. Exclude technical identifiers, logs and user content. Preserve existing translations during metadata-only edits. If no localization system exists, follow local conventions and raise any proposed infrastructure change under section 6. Record unresolved resource dependencies in the handoff. A translation request alone does not make a resource available.

Trace new or changed visible and spoken text to the project's editable source. Reuse a key only when its meaning and usage match. Use the existing localization mechanism instead of hardcoded UI copy. Never edit generated translations directly. If the source is inaccessible, report the exact copy, context and integration gap. No separate translation repository or specialist is required.

Use complete messages with typed, reorderable placeholders and locale-specific plural rules. Format dates, numbers and currencies with project locale utilities, preserving underlying values and units. Run applicable resource checks for missing defaults, fallback and argument mismatches. Check long text, larger fonts and right-to-left layouts for overflow. Report any unverified checks.

## 5. Check the increment

Compile affected code where applicable and use targeted static checks or relevant existing tests. Rerun checks when the behavior they protect changes. Record the command, outcome and relevant evidence. An expected failing regression test can precede its fix. After the fix, rerun it. For an unexpected failure, compare against the baseline, diagnose the cause and retry after a targeted correction. Never weaken a check to obtain a pass.

Treat changes to feature enforcement as high risk. Reuse or add focused checks with a controllable provider. Verify that true enables the feature, false blocks direct and background access, and an unavailable value without a valid cache uses the safe default. Switch from true to false and verify rollback at the next supported refresh without data loss. Treat any bypass or failed rollback as a blocker.

Track each task as pending, in progress, implemented but unverified, verified or blocked. Keep unverified dependencies visible. Continue independent work where safe. If a failure persists without new evidence, stop retrying and report the blocker.

## 6. Handle deviations

Resolve routine details locally when behavior, architecture and risk remain within the plan. For a changed requirement, incompatible contract, new dependency outside scope, irreversible migration or materially different design, pause affected work. Show the evidence, affected IDs, options, recommendation and revised checks. Use structured-planning if available. Preserve completed changes. Require approval of the revision and authorization to resume, then recheck the baseline. Otherwise proceed to delivery of the verified increment.

## 7. Commit and push each verified increment

Before selecting the next task, inspect the diff and stage only the intended paths or hunks. Check for secrets, unrelated work and pre-staged changes. Isolate the commit without disturbing the developer’s index. If safe isolation is impossible, pause and report the overlap.

Commit one coherent change with a descriptive message following local conventions. Keep a failing regression test with its fix so the pushed increment passes focused checks. Do not create empty commits for read-only steps. Never bypass hooks. Verify the commit contents, push that commit to the verified task branch and check the remote tip. Record the task ID, commit hash and push result. Repeat this cycle for later fixes discovered during review.

On retry, inspect local and remote history before acting. Reuse an existing commit, retry only missing pushes and stop delivery on divergence. Never force-push. If a check fails or a push is blocked, preserve work and report what remains local. Do not treat an unconfirmed push as delivered.

## 8. Reconcile the implementation with the plan

Inspect the complete base-to-head diff, including earlier pushes, and any remaining local edits. Check ownership, scope, recovery risks and each planned behavior. If implementation is missing, return to section 3. If a required increment check failed, follow section 5. Never defer a known implementation defect to testing.

For each criterion, distinguish the change from the evidence. Record focused checks with their revision, environment and result. Flag stale results, missing assertions, untested paths and prerequisites such as a device or test account. Passing compilation alone does not establish behavior. Verify the remote tip when pushing was authorized.

## 9. Optionally record progress

Honor an explicit instruction first, then an established progress preference. Saving the plan does not authorize progress updates. Without a preference, ask once whether to update the existing task entry, use another existing note or skip. Provide the handoff even if there is no answer.

Resolve the exact issue and entry before writing. Preserve the plan, user notes and status. Append only new progress by plan version and task ID, commit summaries, checks, blockers and next action. Omit secrets. Verify by reading back before retrying uncertain writes. If unavailable, provide copyable text. Do not create a page or close the issue.

## 10. Hand off to Step 5 and stop

Report the workspace, base, branch, revision, approved plan version, completed tasks, changed paths, deviations and rollback precautions. Include each commit hash, descriptive message and push status. Identify any local-only work. Use a compact evidence map.

```text
Criterion | Task and change | Focused check and observed result | Step 5 coverage gap or next check
```

If implementation or required increment checks are incomplete, report the blocker and exact resume point. Otherwise mark the implementation ready for testing, preserving delivery restrictions and outstanding pushes. Never claim full validation from focused checks.

Step 5 owns missing automated tests, the full local unit suite, optional local execution of new UI tests and manual instructions for residual gaps. Only Step 5 may create or reuse a draft after all unit tests and any selected local UI tests pass and the intended revision is pushed. CI/CD validates the draft.

Stop here. Do not create or update a PR, attach evidence, request review, monitor CI, merge, modify tickets or deploy.
