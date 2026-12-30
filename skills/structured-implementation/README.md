# Work on the task

From the repository root, run `python3 install.py structured-implementation --agent codex` or substitute `--agent claude-code`. Installation only copies the skill files.

Use `structured-implementation` after approving a plan. Give an explicit start instruction and identify the checkout. The plan can come from the conversation or an authorized document. Specialist skills are optional unless the project requires one.

> Implement approved DEMO-42 v2 in the current worktree. Start with the regression test. Keep notes unchanged.

## Optional Android scaffolding

Choose `android-feature-scaffolder` during interactive installation to create features, modules, screens or components. For unattended installation, name both skills explicitly. The specialist returns implementation evidence to the parent, which keeps responsibility for incremental commits and pushes.

## Localization

Each increment includes a check for visible and spoken copy, even when no specialist is installed. The agent follows the project’s own resource workflow, whether it uses local files, generated resources or a shared catalog. It checks meaning before reusing a key, preserves placeholders and plural rules, and reports missing resources or pending layout checks. Provide a resource owner or generation command if the project does not document it.

## What happens in Step 4

Each small change gets a focused check, a descriptive commit and an immediate push to the task branch by default. Intermediate classes and interfaces often change several times. Testing every version adds work without improving confidence in the final behavior. For routine changes, compile the affected code, run lightweight checks and reuse relevant tests. Save comprehensive test creation for Step 5, once the implementation settles.

Two exceptions justify writing tests early.

- **Bug fixes.** Reproduce the failure when feasible and show that the same regression test passes after the fix.
- **High-risk changes.** Protect a specific guarantee before building on it. For example, verify that a migration preserves saved filters.

Always honor required project checks and explicit testing instructions. A failed required check blocks that increment. To restrict delivery, say “keep changes uncommitted” or “commit locally only”. Repository permissions still apply.

On resume, identify the approved version and blockers. The agent checks existing work before repeating it and pauses for approval if the design changes. Progress notes are optional and separate from the plan.

## Handoff to Step 5

The report connects each criterion to its implementation, focused evidence and outstanding tests. It includes commit messages, hashes and push status. Step 4 leaves existing PRs untouched and stops before creating a draft.

Step 5 fills automated coverage gaps and runs all unit tests locally. Running new UI tests locally is optional. All unit tests and any selected local UI tests must pass before opening a draft against the pushed revision. Step 6 owns the draft and CI monitoring. Step 5 reserves manual checks for remaining gaps.

[Instructions](SKILL.md) · [Request](examples/input.md) · [Example handoff](examples/output.md) · [Behavioral scenarios](tests/scenarios.md)

## Optional feature toggle support

Choose [feature-toggle-implementer](../feature-toggle-implementer/README.md) independently of Android scaffolding. For unattended installation, run `python3 install.py structured-implementation feature-toggle-implementer --agent codex --yes`. Every new feature needs a Boolean gate even when the specialist is omitted. Check disabled behavior and rollback before handing off the work. The server handles experiment assignment.

## Optional Android loading states

Choose [create-loading-shimmer](../create-loading-shimmer/README.md) for loading placeholders in Compose, Views or hybrid screens. It works independently of the other Step 4 options. For unattended installation, run `python3 install.py structured-implementation create-loading-shimmer --agent codex --yes`.

## Optional Android business components

Choose [android-business-component](../android-business-component/README.md) for a component that maps business data and coordinates actions, such as a restaurant card. Use the scaffolder for a simple control or a screen shell. To install just the parent and business component specialist, run `python3 install.py structured-implementation android-business-component --agent codex --yes`.

## Optional MVI refactoring

Choose [mvi-viewmodel-refactorer](../mvi-viewmodel-refactorer/README.md) for existing Android ViewModels. Give the agent a reference contract and the behaviors that must survive migration. To install just this pair, run `python3 install.py structured-implementation mvi-viewmodel-refactorer --agent codex --yes`.

## Optional Compose migration

Choose [fully-composable-screen-migrator](../fully-composable-screen-migrator/README.md) to replace an existing Android UI while preserving entry points, state and rollback. Identify which hosts must remain and how to verify the old and new paths. Install the pair with `python3 install.py structured-implementation fully-composable-screen-migrator --agent codex --yes`.

## Optional navigation argument migration

Choose [android-navigation-args-migrator](../android-navigation-args-migrator/README.md) when changing how destinations receive, validate or restore arguments. Identify callers that must remain compatible and specify what happens on invalid input. Install the pair with `python3 install.py structured-implementation android-navigation-args-migrator --agent codex --yes`.
