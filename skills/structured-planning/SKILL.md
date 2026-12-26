---
name: structured-planning
description: "Build a reviewable implementation plan for a feature, migration, refactor or complex fix. Use for explicit planning or scoping requests and changes spanning multiple steps, modules or layers. Connect acceptance criteria to tasks and checks, then ask whether to save the approved plan if no preference is set."
---

# Plan the task

Help the developer decide how to deliver a change. Keep discovery, drafting and review read-only. Return the plan in the conversation using Markdown. The only permitted write is the optional approved-plan note in section 7. Never change code, branches, tickets or other documents, publish anything or begin implementation.

Use the full workflow for substantial changes. Skip it for isolated corrections, routine responses to review comments, minor documentation edits and review-only work unless the developer asks for a plan. A small explicit planning request can use a short checklist with the same approval gate.

## 1. Establish the outcome

- Reuse the handoff from `start-jira-task` when available. Identify the issue, platform, workspace, branch, base and any blocked setup. Verify the active checkout before relying on its contents. If it differs, identify the mismatch without switching branches.
- Read the available issue description, acceptance criteria, technical notes and relevant linked material. Distinguish the requested outcome from suggested solutions. Do not repeat setup or ask for information already supplied.
- A brief and a repository are sufficient to start without Jira. When access is missing, continue with available evidence and request only the missing details that affect a decision.
- State the current behavior, desired behavior and exclusions. Give each criterion a stable identifier such as AC1. Preserve existing identifiers. Propose observable examples for vague criteria and label them as proposals until confirmed.

## 2. Investigate the change

1. Search project guides, module READMEs and applicable agent instructions. Follow relevant references to architecture, testing, accessibility and contribution conventions. Record which guidance applies to the target paths.
2. Trace the affected behavior from its entry point through callers, modules, dependencies and data boundaries. Find a comparable implementation and the nearest tests. Identify untested paths and likely regressions. Cite relative paths and symbols for material findings.
3. For PR work, check ownership rules on the target branch for existing and proposed paths. Read matching team guidance and available team skills before finalizing the approach. Flag uncovered new paths for review. If the base or ownership data is unavailable, report the gap without guessing an owner.
4. Separate observations, assumptions and unresolved conflicts. Respect instruction precedence. If evidence leaves a consequential choice open, explain its impact and ask a focused question. Continue independent discovery. Keep the plan in draft while blockers remain.

## 3. Choose an approach and relevant skills

Scan available project and user skill descriptions against the proposed work. Read relevant instructions and identify the applicable skill beside each task. Use `rfc-review` for an applicable engineering proposal and `grill-with-docs` when the developer requests a documentation-based challenge. If a skill is unavailable, describe the equivalent manual check. Never claim a review took place without evidence.

For consequential choices, compare viable approaches against the same criteria, including fit with existing code, complexity, compatibility, migration cost and reversibility. Recommend one and explain the trade-off. Avoid inventing alternatives for a straightforward change. Describe failure signals, how to limit impact and how to roll back or recover data if reversal is unsafe.

## 4. Design the verification strategy

Discover checks from repository scripts, build configuration, CI and contribution guides. Prefer the narrowest meaningful check first, then broader regression coverage. Examples include Gradle tests, Detekt and Android Lint for Android, XCTest and SwiftLint for iOS, or service tests and contract checks for a backend. Include only relevant tools.

For each check, give the command or manual procedure, prerequisites and observable success condition. Mark unverified commands and missing tools explicitly. Offer a feasible fallback and state what remains unverified. Schedule checks for implementation. Do not run builds, tests or automatic fixes during planning.

## 5. Present the plan

Use this order and keep the detail proportional to the change.

1. **Summary** — State the outcome and recommended approach in one sentence.
2. **Scope and evidence** — Include exclusions, relevant workspace context, code references, guidance reviewed and discovery gaps. Redact secrets and personal details.
3. **Design decision** — Explain trade-offs, risks, rollout and recovery.
4. **Ordered tasks** — Assign IDs such as T1. Start with discovery findings already established. Order remaining work by dependency. For each task give affected paths, action, prerequisites, applicable skill or manual method, execution mode and completion check. Include affected tests, static checks, standards review and ownership verification where relevant. Default to direct execution. Suggest delegation only when supported and authorized.
5. **Acceptance coverage** — Map every criterion to one or more task IDs, a verification method and an expected result. Account for each task through a criterion or an explicit engineering requirement. Flag any gaps.
6. **Open decisions and status** — List blockers separately from assumptions. Mark future work and checks as pending. Do not report planned checks as passing.

Example coverage entry:

> AC1 · Returning from a detail screen preserves the selected filter. T1 retains filter state and T2 adds a navigation regression test. Select a filter, open a result and go back. Verify the same filter remains selected and every visible result matches it.

## 6. Obtain developer approval

- **Draft** — Resolve blockers and missing acceptance coverage before requesting approval.
- **Awaiting approval** — Ask the developer to approve the specific plan or identify revisions. Silence and prior ticket approval do not count.
- **Revision requested** — Revisit affected evidence, decisions, dependencies and checks. Summarize the changes and present the revised plan for fresh approval.
- **Approved** — Hand off the agreed plan, acceptance coverage, remaining risks and first task for Step 4. Apply the note preference below, then stop. Implementation requires a separate instruction.

## 7. Optional approved-plan note

Only after explicit approval of the current version, use the developer’s latest instruction for this plan first, then any standing preference specifically for saving approved plans. Step 2 journaling alone sets no plan preference. Never save a draft or superseded version.

- **Disabled or declined** — Stop without a prompt or note access.
- **Enabled or requested** — Proceed to the authorized destination without repeating the save question. Clarify a missing target separately.
- **No preference** — Ask once for this approved version and wait. Do not open or modify notes before the developer chooses.

> Would you like to save the approved implementation plan?
>
> A. Update the existing task note from Step 2.
>
> B. Choose another existing note.
>
> C. Skip documentation.

For A, use only the Step 2 entry. If its reference is missing, ask for it. For B, request the destination if needed and use only that note. For C, stop. Silence leaves saving off and the plan approved. On an unclear reply, clarify without writing. Do not repeat the prompt on a retry or treat a one-time choice as a standing preference. A new approved revision gets a fresh choice unless a preference applies.

### Save only when enabled

- **Find the existing entry.** Reuse the Step 2 journal reference, date and exact issue key, even if planning finishes on another day. Alternatively use a developer-specified existing note or block. With no ticket, require an unambiguous target. Use only the authorized integration or location. If the destination is missing, ambiguous, completed or shared beyond the intended audience, ask for clarification before writing. Never guess today's note, create a page or fall back to another service.
- **Record the agreed version.** Add an “Approved plan” section under the task with its version, goal, decision and rationale, ordered task IDs and actions, acceptance checks and expected outcomes, risks, rollback and first pending task. Keep implementation and verification marked pending. Omit secrets and unrelated private context. Preserve existing status, timestamps, links, comments and progress.
- **Respect the format.** Use nested bullets under the existing Logseq block, an indented section under the matching Obsidian or Markdown task, or child blocks in the specified Notion page through an authorized connector. Follow equivalent local conventions in other note apps. Do not write to Jira, a glossary or an ADR.
- **Retry safely.** Read the target before writing. Skip an identical version. Append a newly approved revision once, preserving prior versions. If the same version differs, the entry changed unexpectedly or the write result is uncertain, re-read and resolve conflicts before retrying. Never overwrite manual edits.
- **Verify and stop.** Read back the entry and check that the approved version appears once and unrelated progress is intact. Report saved, already present, blocked or unverified. If access or verification fails, give a copyable summary and explain the limitation. An optional note failure never revokes approval or starts implementation.
