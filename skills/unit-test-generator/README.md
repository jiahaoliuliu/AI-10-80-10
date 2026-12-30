# Unit test generator

Use [unit-test-generator](SKILL.md) independently or during Step 5 to cover missing unit behavior. It discovers local conventions, creates or updates focused tests and runs affected checks. Each case has explicit Arrange, Act and Assert sections.

The goal is to make the failing contract easy to identify. Test shared logic at its source and isolate unrelated callers. Keep failures that expose separate broken promises.

See the [request](examples/input.md), [illustrative result](examples/output.md) and [behavioral scenarios](tests/scenarios.md).

For Kotlin or Java Android modules, the optional `android-unit-test-generator` companion covers architecture, coroutine scheduling and Gradle variant selection. Include its name before `--agent` in both commands below to install it too.

## Installation

From the repository root, preview the target and install the skill.

```sh
python3 install.py unit-test-generator --agent codex --dry-run
python3 install.py unit-test-generator --agent codex --yes
```

Use `claude-code` for Claude Code. To install both Step 5 skills, include `structured-testing` before `unit-test-generator`. Installing the parent alone works without this helper.

## Request a test

> Extend the shipping tests for the free-shipping threshold. Verify the regression against the previous revision if available. Keep all changes local.

Provide the intended behavior, affected code and any known failures. A diff, task description or plan is enough if it identifies the contract. The skill uses local conventions and can work offline.

- **Create** a suite for a new contract.
- **Extend** the closest suite for uncovered behavior.
- **Update** expectations only for an approved behavior change.

## Read the results

Look for the specific condition that failed, expected and actual values, commands run and gaps. A test of a caller with a fixed quote verifies the caller's decision. A separate integration check can verify the actual quote provider. Multiple meaningful failures should remain visible.

The generator runs focused and affected tests. The developer or `structured-testing` handles production fixes, the full required suite and delivery. A blocked runner, empty discovery or unavailable before-fix revision is reported explicitly.

## Check the examples

Run `python3 -B tests/test_generator.py -v` from this directory. The offline checks exercise the example in temporary directories using Python's standard library. The skill itself works with the project's test framework. The scenario list also covers decisions requiring agent evaluation.
