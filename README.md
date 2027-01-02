# AI 10/80/10 (Work in progress)

A practical approach to AI-assisted software development, with reusable skills to support each stage.

Inspired by the delegation principle in [Dan Martell](https://www.linkedin.com/in/dmartell/)’s [Buy Back Your Time](https://www.goodreads.com/en/book/show/60880804-buy-back-your-time), this repository adapts the idea to working with AI on software.

## The rule

| Stage | Focus | Developer’s responsibility |
| --- | --- | --- |
| First 10% | Define the requirements with AI | Explain the problem, explore the codebase, clarify constraints, and agree on acceptance criteria and a plan. |
| Middle 80% | Let AI implement | Give AI the context and tools to write code, run checks, and resolve routine issues. Stay available for decisions that change scope or behavior. |
| Final 10% | Verify and deliver | Review the diff, validate the user flow and test evidence, and prepare the change for delivery. |

The percentages are a guideline, not a fixed time budget. Discovery and verification should take as long as the task requires. The developer remains responsible for the outcome.

**Define together. Let AI execute. Verify and deliver.**

## Articles

1. [The 10–80–10 Rule of AI](https://jiahaoliuliu.com/the-10-80-10-rules-of-ai-e1b42851c9c9) introduces the three stages of AI-assisted development. Browse the [skills by stage](#ai-skills).
2. [Part 1, Step 1 — Prepare the Task](https://jiahaoliuliu.com/the-10-80-10-rules-of-ai-part-1-step-1-prepare-the-task-bc169bbf71e3) shows how to turn a bug report into a Jira ticket. Follow the [worked example](docs/step-1.md) or explore the five skills.
   - Understand the codebase with [onboard-me](skills/onboard-me/README.md) and review recent changes with [loop-me-in](skills/loop-me-in/README.md).
   - Clarify requirements with [grill-me](skills/grill-me/README.md).
   - Use [create-jira-ticket](skills/create-jira-ticket/README.md) for a new issue or [update-jira-ticket](skills/update-jira-ticket/README.md) for an existing one.
3. [Part 1, Step 2 — Start the Task](https://jiahaoliuliu.com/the-10-80-10-rules-of-ai-part-1-step-2-start-the-task-baa427ec2eed) shows how to use [start-jira-task](skills/start-jira-task/README.md) to prepare a Git workspace, update Jira and resume interrupted work. Follow the [Step 2 walkthrough](docs/step-2.md).
4. [Part 1, Step 3 — Plan the Task](https://jiahaoliuliu.com/the-10-80-10-rule-of-ai-part-1-step-3-plan-the-task-fa707599ded0) shows how to use [structured-planning](skills/structured-planning/README.md) to turn acceptance criteria into an implementation plan. Follow the [Step 3 walkthrough](docs/step-3.md).
   - Optionally, review a technical proposal with [rfc-review](skills/rfc-review/README.md) or challenge design assumptions against project documentation with [grill-with-docs](skills/grill-with-docs/README.md).
5. [Part 2, Step 4 — Work on the Task (I)](https://jiahaoliuliu.com/the-10-80-10-rule-of-ai-part-2-step-4-work-on-the-task-8923c12e26e6) follows a Favorites feature from an approved plan to an implementation ready for testing.
   - Use [structured-implementation](skills/structured-implementation/README.md) to implement, check, commit and push small changes. Step 5 validates the implementation. Step 6 creates or reuses the draft PR and monitors CI.
   - Control access and test rollback with [feature-toggle-implementer](skills/feature-toggle-implementer/README.md).
6. [Part 2, Step 4 — Work on the Task (II)](https://medium.com/@jiahaoliuliu/the-10-80-10-rule-of-ai-part-2-step-4-work-on-the-task-ii-9cce5885bf96) returns to Favorites to show how six optional Android skills help preserve existing behavior as the app evolves.
   - Add loading placeholders with [create-loading-shimmer](skills/create-loading-shimmer/README.md) while keeping saved restaurants visible during refresh.
   - Build the Favorites button with [android-feature-scaffolder](skills/android-feature-scaffolder/README.md) using the app’s existing UI patterns.
   - Reuse the restaurant row in Search with [android-business-component](skills/android-business-component/README.md).
   - Refactor the Favorites ViewModel with [mvi-viewmodel-refactorer](skills/mvi-viewmodel-refactorer/README.md) while preserving request ordering and navigation.
   - Move the list to Jetpack Compose with [fully-composable-screen-migrator](skills/fully-composable-screen-migrator/README.md) and keep the XML layout available for rollback.
   - Rename navigation arguments with [android-navigation-args-migrator](skills/android-navigation-args-migrator/README.md) while keeping older notification links working.
7. [Part 2, Step 5 — Test the Implementation (I)](https://jiahaoliuliu.com/the-10-80-10-rule-of-ai-part-2-step-5-test-the-implementation-i-79d446dd3300) uses two taps on the Favorites button to explore how five platform-independent skills detect duplicate requests and verify what users see.
   - Map acceptance criteria to existing tests and report remaining gaps with [structured-testing](skills/structured-testing/README.md).
   - Check how the app handles a second tap with [unit-test-generator](skills/unit-test-generator/README.md) and count requests reaching the server with [integration-test-generator](skills/integration-test-generator/README.md).
   - Verify that users can retry a failed save with [ui-test-generator](skills/ui-test-generator/README.md).
   - Use [manual-test-plan](skills/manual-test-plan/README.md) for questions that need human judgment, such as whether users understand that a save is in progress.
8. [Part 2, Step 5 — Test the Implementation (II)](https://medium.com/@jiahaoliuliu/the-10-80-10-rule-of-ai-part-2-step-5-test-the-implementation-ii-a6cac8b5f3ba) follows a pending Favorites save through a screen rotation and shows how four optional Android skills test the feature.
   - Check that the ViewModel ignores a second tap while saving with [android-unit-test-generator](skills/android-unit-test-generator/README.md).
   - Verify that a rejected save preserves existing favorites in Room with [android-integration-test-generator](skills/android-integration-test-generator/README.md).
   - Test whether “Saving…” stays visible after activity recreation using Robolectric or instrumentation with [android-ui-test-generator](skills/android-ui-test-generator/README.md).
   - Plan a check with [android-manual-test-plan](skills/android-manual-test-plan/README.md) to find out whether TalkBack users can tell that the save is still in progress.
9. [Part 2, Step 6 — Create the Draft Pull Request and Monitor CI](https://jiahaoliuliu.com/the-10-80-10-rule-of-ai-part-2-step-6-create-the-draft-pull-request-and-monitor-ci-ea7302b80900) follows the Favorites draft PR through a failing landscape test and shows how seven platform-independent skills prepare it for internal review.
   - Coordinate the workflow with [structured-pull-request](skills/structured-pull-request/README.md) using the test results and outstanding checks from Step 5.
   - Explain why “Saving…” should stay visible during rotation with [create-pull-request-description](skills/create-pull-request-description/README.md).
   - Open a draft with [create-pull-request](skills/create-pull-request/README.md) or refresh the existing one with [update-existing-pr](skills/update-existing-pr/README.md) while preserving the author’s edits.
   - Verify and attach the approved recording with [manage-pr-visual-evidence](skills/manage-pr-visual-evidence/README.md).
   - Confirm that CI ran the landscape test on the latest commit with [monitor-pr-ci](skills/monitor-pr-ci/README.md) and investigate the race between the server response and the test assertion with [diagnose-ci-failure](skills/diagnose-ci-failure/README.md).
10. [Part 3, Step 7 — Review the Implementation](https://jiahaoliuliu.com/the-10-80-10-rule-of-ai-part-3-step-7-review-the-implementation-59ca1211d389) shows how a rejected save can leave an item in Favorites even when every CI check passes.
    - Compare the implementation with the approved plan and acceptance criteria using [structured-review](skills/structured-review/README.md).
    - Distinguish the draft PR from an unpublished local fix with [review-pr-locally](skills/review-pr-locally/README.md).
    - Trace the missing rollback with [review-code-changes](skills/review-code-changes/README.md) and check whether a test would catch it with [review-test-coverage](skills/review-test-coverage/README.md).
    - Spot a clipped title when Favorites is disabled with [review-ui-changes](skills/review-ui-changes/README.md).
    - Verify who owns the new Favorites module with [review-code-ownership](skills/review-code-ownership/README.md).
    - For Android, optionally extend these checks with [android-code-review](skills/android-code-review/README.md), [android-test-coverage-review](skills/android-test-coverage-review/README.md) and [android-ui-review](skills/android-ui-review/README.md).

## Install skills

From this checkout, use Python 3.9 or newer. No packages are required.

```sh
python3 install.py --list
python3 install.py --stage first-10 --agent codex --dry-run
python3 install.py --stage first-10 --agent codex
```

See the [installation guide](docs/installation.md) for individual skills, Claude Code, project installs and backups.

## AI skills

The [`skills/`](skills/) directory contains reusable instructions for AI coding agents. Each skill lives in its own directory with a `SKILL.md` entry point and any supporting resources it needs.

See the [skills guide](skills/README.md) for the expected structure.

### First 10% · Define the work

- [Challenge a brief using documentation](skills/grill-with-docs/SKILL.md)
- [Challenge a task brief](skills/grill-me/SKILL.md)
- [Create a Jira issue](skills/create-jira-ticket/SKILL.md)
- [Explore a repository, feature or flow](skills/onboard-me/SKILL.md)
- [Plan an implementation](skills/structured-planning/SKILL.md)
- [Refine a Jira issue](skills/update-jira-ticket/SKILL.md)
- [Review an engineering proposal](skills/rfc-review/SKILL.md)
- [Start a Jira task](skills/start-jira-task/SKILL.md)
- [Summarize recent changes](skills/loop-me-in/SKILL.md)

### Middle 80% · Implement and test

#### Step 4 · Implement the plan

- [Implement an approved plan](skills/structured-implementation/README.md)
- [Build an Android business component](skills/android-business-component/README.md)
- [Create an Android loading shimmer](skills/create-loading-shimmer/README.md)
- [Implement a feature toggle](skills/feature-toggle-implementer/SKILL.md)
- [Migrate Android navigation arguments](skills/android-navigation-args-migrator/README.md)
- [Migrate an Android screen to Compose](skills/fully-composable-screen-migrator/README.md)
- [Refactor an Android ViewModel to MVI](skills/mvi-viewmodel-refactorer/README.md)
- [Scaffold an Android feature](skills/android-feature-scaffolder/SKILL.md)

#### Step 5 · Test the implementation

- [Validate the implementation and report evidence for Step 6](skills/structured-testing/README.md) · [Flow chart](docs/diagrams/step-5.png) · [Mermaid source](docs/diagrams/step-5.mmd)
- [Generate focused unit tests](skills/unit-test-generator/README.md) (optional)
  - [Generate Android unit tests](skills/android-unit-test-generator/README.md) (optional Android companion)
- [Generate focused integration tests](skills/integration-test-generator/README.md) (optional)
  - [Generate Android integration tests](skills/android-integration-test-generator/README.md) (optional Android companion)
- [Generate automated UI tests](skills/ui-test-generator/README.md) (optional)
  - [Generate Android UI tests](skills/android-ui-test-generator/README.md) (optional Android companion) · [Flow chart](docs/diagrams/android-ui-testing.png) · [Mermaid source](docs/diagrams/android-ui-testing.mmd)
- [Plan remaining manual validation](skills/manual-test-plan/README.md) (optional, after automated testing)
  - Use [android-manual-test-plan](skills/android-manual-test-plan/README.md) for Android device selection and assisted human checks.

#### Step 6 · Create the draft pull request and monitor CI

- [Prepare or reuse a draft and follow CI](skills/structured-pull-request/README.md)
  - Use [create-pull-request-description](skills/create-pull-request-description/README.md) to draft or revise the title and body without publishing (optional).
  - Use [create-pull-request](skills/create-pull-request/README.md) to create and verify an authorized draft for a tested branch (optional).
  - Use [update-existing-pr](skills/update-existing-pr/README.md) to synchronize an existing request while preserving author edits and review status (optional).
  - Use [manage-pr-visual-evidence](skills/manage-pr-visual-evidence/README.md) to verify screenshots, recordings and diagrams and attach approved media to an existing request (optional).
  - Use [monitor-pr-ci](skills/monitor-pr-ci/README.md) to check the current revision, verify deferred tests and watch CI with configurable recovery (optional).
  - Use [diagnose-ci-failure](skills/diagnose-ci-failure/README.md) to trace failed checks to their likely cause and recommend the next action (optional).
- [Flow chart](docs/diagrams/step-6.png) · [Mermaid source](docs/diagrams/step-6.mmd)
- [Sequence diagram](docs/diagrams/step-6-sequence.png) · [Mermaid source](docs/diagrams/step-6-sequence.mmd)

### Final 10% · Verify and deliver

#### Step 7 · Review the implementation

- [Review the full change against the plan, requirements and test evidence](skills/structured-review/README.md) before human sign-off.
  - Inspect exact revisions, stacked changes and existing feedback with [review-pr-locally](skills/review-pr-locally/README.md) (optional).
  - Trace behavior and regressions with [review-code-changes](skills/review-code-changes/README.md). Add [android-code-review](skills/android-code-review/README.md) for Android implementation checks.
  - Check regression protection with [review-test-coverage](skills/review-test-coverage/README.md). Add [android-test-coverage-review](skills/android-test-coverage-review/README.md) for Android test evidence.
  - Review visual changes with [review-ui-changes](skills/review-ui-changes/README.md) and its optional [Android companion](skills/android-ui-review/README.md).
  - Check current and proposed ownership with [review-code-ownership](skills/review-code-ownership/README.md) (optional).
- [Flow chart](docs/diagrams/step-7.png) · [Mermaid source](docs/diagrams/step-7.mmd)

See the [installation guide](docs/installation.md#step-7-internal-review).

## Contributing

Add focused skills that help define, implement, or verify a concrete task. State prerequisites, expected inputs, workflow, and completion criteria. Keep credentials, private company instructions, and personal data out of contributions, and ensure you have permission to share any material you include.

## License

[Apache License 2.0](LICENSE).
