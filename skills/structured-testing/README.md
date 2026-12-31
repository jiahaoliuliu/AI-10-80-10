# Test the implementation

Use `structured-testing` for Step 5 of the middle 80%. It checks the complete solution against the acceptance criteria and reports whether the tested revision can move to Step 6. It works across platforms, with or without the Step 4 handoff.

## Install

From the repository root, preview the files and then install.

```sh
python3 install.py structured-testing --agent codex --dry-run
python3 install.py structured-testing --agent codex --yes
```

Substitute `claude-code` for `codex` to install for Claude Code. Installing this skill copies instructions, examples and tests. It does not execute your project or contact a PR host.

Choose `unit-test-generator` for isolated behavior, `integration-test-generator` for component interactions and `ui-test-generator` for user journeys. These specialists are optional and work independently. Add the desired names before `--agent` in both commands. The parent still runs the complete required suite.

## Start or resume

> Test the Favorites changes against the approved plan. Add missing automated coverage. Leave new UI tests to CI. Keep all edits local and skip notes.

Provide the task or acceptance criteria, workspace, base branch and delivery limits. On resume, share the previous report and any changed prerequisites. The agent checks the current revision, including local edits, before reusing evidence. It can work from supplied requirements if a ticket or planning integration is unavailable.

The project supplies the build tools, fixtures and test environment. Git supports revision checks and commits. Read project configuration to verify deferred UI test selection. No PR host or live CI access is needed. No complementary skill is required. If a tool is unavailable, the agent reports what it could verify and what remains.

## Mixed test suites

Report what each case verifies and where it ran. For example, a Robolectric UI scenario can run in a JVM task alongside unit and integration tests. Count the scenario once, reuse matching evidence and keep device-specific checks separate. See the [mixed suite example](examples/mixed-suite.md).

## What runs locally

1. Map each criterion to observable behavior. Keep existing regression tests and fill gaps in small groups.
2. Run focused checks after each group. When authorized, commit and push each verified group separately.
3. Build where applicable and run the complete local unit suite and mandatory project checks against the final revision. Rerun after corrections.
4. For new UI tests, choose **Always**, **Never** or **Ask**. By default the agent asks once when a choice is needed. A selected run must pass. If deferred, confirm the CI job includes the tests. Mandatory project checks include any bundled UI cases. Do not start extra optional runs when declined. Clarify a direct conflict with an explicit prohibition instead of silently narrowing the suite.

A pre-existing failure, skipped required test or unexpected empty suite cannot satisfy a required check. The default recovery limit is three unsuccessful attempts per failure. The agent stops earlier if a change requires a decision. After reviewing automation, optionally use `manual-test-plan` to isolate the remaining human judgments. Include its name before `--agent` to install it. An empty checklist can coexist with unresolved automated checks.

## Report and handoff

For each acceptance criterion, record expected behavior, the test, observed result and remaining work. Distinguish passed, failed, skipped, blocked and pending checks. Include commands, corrections, local edits, branch and revision, push status and any authorization limits. Save results in an existing task note only with consent.

- **Ready for Step 6** requires complete implementation, passing local checks, confirmed coverage for deferred UI tests and a verified remote tip matching the tested changes. Include the job and pending cases. A job definition cannot prove execution.
- **Local validation complete** covers a successful local-only run. Keep unpublished work local and report what still needs verification before handoff.
- **Blocked** identifies missing evidence, environment, approvals or a mismatched revision. **Failed** records a required failure after recovery. Both include the next action. A partial run proves only the selected checks.

Step 5 stops here. Step 6 creates or reuses an authorized draft PR and monitors CI. If it returns a failure, resume testing on the affected revision and refresh the report. An existing PR stays untouched throughout Step 5.

[Skill instructions](SKILL.md) · [Example requests](examples/input.md) · [Example reports](examples/output.md) · [Scenarios and offline tests](tests/scenarios.md)
