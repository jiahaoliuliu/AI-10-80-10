# Plan an implementation

Use `structured-planning` to decide how to deliver a feature, migration, refactor or complex fix. It reads the available evidence and returns a plan in the conversation. Planning leaves code, tickets and branches untouched. Saving the approved plan to an existing note is optional.

## Get started

From the repository root, run `python3 install.py structured-planning --agent codex`. For Claude Code, use `--agent claude-code`. Open the target checkout and ask for a plan.

> $structured-planning Plan DEMO-42 using the workspace from Step 2. Compare keeping the current results with refreshing them. Show how we will verify every acceptance criterion.

Without a ticket, describe the current behavior, desired outcome and exclusions. For example, “Plan how to keep selected filters when I return from details. A new search should still start with no filters.” Git helps verify the checkout and ownership rules. Supply a branch summary or relevant excerpts if access is unavailable.

## Review the plan

Check the evidence first. Can you follow the behavior through the named files? Look for an explanation of the chosen design, risks, recovery and an ordered checklist. Every acceptance criterion should have a task and a check that could fail if the change is wrong.

A Step 2 handoff is optional. The skill can use an available RFC review skill for an engineering proposal or a documentation challenge skill on request. Neither is required. Missing tools and manual alternatives should be visible in the plan.

## Revise or approve

Ask for a specific revision, such as “Add a case where availability changes while details are open.” Review the new coverage before approving that version. Approval ends planning. The optional note handoff follows approval. Give a separate instruction to begin implementation.

## Keep the plan with your progress

> After I approve the plan, save it under the existing DEMO-42 entry in the Logseq journal from Step 2.

With no preference, the skill asks once after you approve each version.

> Would you like to save the approved implementation plan?
>
> A. Update the existing task note from Step 2.
>
> B. Choose another existing note.
>
> C. Skip documentation.

Saving stays off until you opt in. Logging the task in Step 2 does not opt you in. With a standing save preference, the skill saves without asking again. With a skip preference, it finishes silently. A direct instruction for this plan overrides either preference. Silence leaves your notes untouched and your approval intact.

You can also specify an existing Obsidian or Markdown entry, a Notion page or another supported note. Supply the original location if the handoff does not identify it. No new note is created. The skill checks for an existing version before saving and reports whether it could verify the result.

[Sample input](examples/input.md) · [Expected output](examples/output.md) · [Behavioral tests](tests/scenarios.md) · [Agent instructions](SKILL.md)
