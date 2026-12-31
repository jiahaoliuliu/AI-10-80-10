# UI test generator

Use [ui-test-generator](SKILL.md) with a changed user journey and its acceptance criteria. It can work independently or alongside Step 5. It adapts to the existing framework and keeps local execution optional unless selected or required.

See the [request](examples/input.md), [illustrative response](examples/output.md) and [behavioral cases](tests/scenarios.md).

For Android UI tests on Robolectric or instrumentation, optionally include `android-ui-test-generator` before `--agent` in both commands below. It covers Compose, Espresso, device selection and variant-specific evidence.

## Installation

From the repository root, preview the destination and install the skill.

```sh
python3 install.py ui-test-generator --agent codex --dry-run
python3 install.py ui-test-generator --agent codex --yes
```

Use `claude-code` for Claude Code. To install alongside the Step 5 parent, add `structured-testing` before the generator name. Unit and integration reports help focus the scenarios and are optional.

## Give the agent a user journey

> Cover the standard account export menu. Permissions load asynchronously. Verify the feature is hidden after access resolves. Run locally and keep evidence private.

Provide the expected behavior, test environment and any execution limits. Use **create** for new journeys, **extend** for missing states and **update** for approved changes. For **review** or **stabilization**, supply the first failure and the smallest reproducible sequence.

## Read the evidence

Each test has explicit Arrange, Act and Assert sections. Look for an independent starting state, a single user objective and an observable result. A negative assertion needs positive evidence that loading completed. A passing retry leaves the original failure in the report.

The generator returns the environment, commands, results, cleanup, artifacts and gaps. If execution is deferred, confirm the CI job selects these tests. The parent owns delivery. See [design](references/design-and-isolation.md), [execution](references/execution-and-stability.md) and [diagnosis](references/debugging-and-review.md).

## Verify the examples

Run `node --test tests/ui.test.cjs` from this directory with a recent Node.js, a resolvable `playwright-core` module and Chrome installed. These requirements apply only to the sample suite. It uses isolated headless contexts and intercepted local fixtures, without accounts or live services. Missing browser tooling prevents execution. The examples demonstrate rendered behavior and leave provider compatibility, assistive technology and other platforms unverified.
