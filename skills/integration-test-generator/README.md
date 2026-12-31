# Integration test generator

Use [integration-test-generator](SKILL.md) during Step 5 or on its own. Supply a change and the expected interaction. A unit coverage report helps identify which collaborators were replaced in earlier tests.

For Android projects, the optional `android-integration-test-generator` companion selects the module, variant and runtime for each interaction. The shared generator can still run independently.

> Verify that a saved order is visible to another connection. Keep everything local and report any infrastructure gaps.

The generator uses the project's test framework, isolates each case and runs affected checks. It names both sides of each tested interaction and explains what a simulated dependency leaves unverified. Mandatory local checks cannot be deferred. The parent skill handles delivery.

See the [request](examples/input.md), [worked example](examples/output.md) and [behavioral scenarios](tests/scenarios.md).

## Installation

From the repository root, preview the destination before installing.

```sh
python3 install.py integration-test-generator --agent codex --dry-run
python3 install.py integration-test-generator --agent codex --yes
```

Substitute `claude-code` for Claude Code. To include the Step 5 parent, add `structured-testing` before the generator name. Unit testing reports are optional.

## Selecting a boundary

- **Create** a test where an interaction has no coverage. Name both components and the observable contract.
- **Extend** the closest suite for a missing failure path, rollback or compatibility case.
- **Update** an expectation only when the approved contract changes.

For example, a test can verify that the client sends the agreed request to a controlled server. Record provider compatibility separately until there is evidence from the provider. Keep unrelated dependencies isolated.

## Reading the report

Look for the tested revision, real and simulated components, commands, results per run, cleanup and remaining risks. A required local failure blocks the handoff. Eligible CI-only checks remain pending until the relevant job runs. If a service is unavailable, supply the existing setup instructions or a safe environment.

## Offline verification

Run `python3 -B tests/test_integration.py -v` in this directory. The checks exercise the documented example using disposable SQLite files and Python's standard library. SQLite is an example, not a requirement for using the generator. See the behavioral scenarios for additional agent decisions.
