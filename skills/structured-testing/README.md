# Test the implementation

Use `structured-testing` for Step 5 of the middle 80%. It checks the complete solution against the acceptance criteria and prepares an authorized draft pull request. It works across platforms, with or without the Step 4 handoff.

## Install

From the repository root, preview the files and then install.

```sh
python3 install.py structured-testing --agent codex --dry-run
python3 install.py structured-testing --agent codex --yes
```

Substitute `claude-code` for `codex` to install for Claude Code. Installing this skill copies instructions, examples and tests. It does not execute your project or contact a PR host.

Choose `unit-test-generator` for isolated behavior, `integration-test-generator` for component interactions and `ui-test-generator` for user journeys. All three are optional and work independently. Add the desired names before `--agent` in both commands. The parent still runs the complete required suite.

## Start or resume

> Test the Favorites changes against the approved plan. Add missing automated coverage. Leave new UI tests to CI. Keep all edits local and skip notes.

Provide the task or acceptance criteria, workspace, base branch and delivery limits. On resume, share the previous report and any changed prerequisites. The agent checks the current revision, including local edits, before reusing evidence. It can work from supplied requirements if a ticket or planning integration is unavailable.

The project supplies the build tools, fixtures and test environment. Git supports revision checks and commits. An authorized hosting integration or CLI supports draft PRs and CI inspection. No complementary skill is required. If a tool is unavailable, the agent reports what it could verify and what remains.

## What runs locally

1. Map each criterion to observable behavior. Keep existing regression tests and fill gaps in small groups.
2. Run focused checks after each group. When authorized, commit and push each verified group separately.
3. Build where applicable and run the complete local unit suite and mandatory project checks against the final revision. Rerun after corrections.
4. For new UI tests, choose **Always**, **Never** or **Ask**. By default the agent asks once when a choice is needed. A selected run must pass. If deferred, confirm the CI job includes the tests. Mandatory project checks take precedence.

A pre-existing failure, skipped required test or unexpected empty suite cannot satisfy a required check. The default recovery limit is three unsuccessful attempts per failure. The agent stops earlier if a change requires a decision. After reviewing automation, optionally use `manual-test-plan` to isolate the remaining human judgments. Include its name before `--agent` to install it. An empty checklist can coexist with unresolved automated checks.

## Report and delivery

The report distinguishes checks that passed, failed, were skipped, are pending or are blocked. A local-only report identifies uncommitted changes. A passing local run alone does not establish PR readiness.

For authorized delivery, the agent verifies the pushed revision, creates or reuses one draft, preserves reviewer and author edits and checks CI on that revision. Step 6 can begin while required jobs run. Step 7 waits for required CI success and developer approval. The skill leaves the PR in draft. A separate preference controls updates to an existing task note.

[Skill instructions](SKILL.md) · [Example requests](examples/input.md) · [Example reports](examples/output.md) · [Scenarios and offline tests](tests/scenarios.md)
