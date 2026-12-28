# Work on the task

From the repository root, run `python3 install.py structured-implementation --agent codex` or substitute `--agent claude-code`. Installation only copies the skill files.

Use `structured-implementation` after approving a plan. Give an explicit start instruction and identify the checkout. The plan can come from the conversation or an authorized document. Specialist skills are optional unless the project requires one.

> Implement approved DEMO-42 v2 in the current worktree. Start with the regression test. Keep notes unchanged.

## Optional Android scaffolding

Choose `android-feature-scaffolder` during interactive installation to create features, modules, screens or components. For unattended installation, name both skills explicitly. The specialist returns implementation evidence to the parent, which keeps responsibility for commits, pushes and the draft PR.

## Localization

Each increment includes a check for visible and spoken copy, even when no specialist is installed. The agent follows the project’s own resource workflow, whether it uses local files, generated resources or a shared catalog. It checks meaning before reusing a key, preserves placeholders and plural rules, and reports missing resources or pending layout checks. Provide a resource owner or generation command if the project does not document it.

## How testing works

The agent maps each acceptance criterion to an automated assertion and fills missing coverage before delivery. A UI test waiting for a device stays on the Step 5 run list. Only a remaining gap that needs human observation gets manual instructions. If every behavior is covered, the agent skips the manual plan entirely.

On resume, name the approved version and any known blockers. The agent checks existing changes before repeating work. It pauses for approval if a new design is needed. Saving progress is optional and separate from saving the plan.

By default each small change gets a focused check, a commit and an immediate push to the task branch. After the final review, the agent opens one draft PR or reuses the existing draft. Step 5 covers wider testing. The PR stays in draft.

To narrow delivery, say “keep changes uncommitted”, “commit locally only” or “push without a PR”. Repository permission rules still apply.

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
