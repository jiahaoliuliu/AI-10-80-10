# Android unit test generator

Use [android-unit-test-generator](SKILL.md) independently or alongside the generic unit test generator in Step 5. Supply a Kotlin or Java target and its intended behavior. The skill chooses the closest existing test harness, generates focused cases and checks Gradle execution evidence.

Start with [example requests](examples/input.md), [illustrative results](examples/output.md) and [behavioral scenarios](tests/scenarios.md). For a real run, identify the affected checkout and any variant constraints. This skill leaves application edits and delivery to the developer or parent workflow.

## Installation

Preview and install from the repository root.

```sh
python3 install.py android-unit-test-generator --agent codex --dry-run
python3 install.py android-unit-test-generator --agent codex --yes
```

Substitute `claude-code` for Claude Code. To install together with the generic generator, add `unit-test-generator` before the Android skill name. The interactive Step 5 installer offers the Android companion after the unit generator is selected.

## Choose a target

> Extend the receipt tests for a successful save. Observe the one-time effect before triggering Save. Run focused tests and the affected debug suite. Keep changes local.

Create missing suites, extend uncovered behavior or update expectations for an approved contract change. Start with [architecture and isolation](references/architecture-and-isolation.md). Use [mocking and fixtures](references/mocking-and-fixtures.md) to keep unrelated failures out of callers and [coroutines and flows](references/coroutines-and-flows.md) to control timing.

## Read the report

Check which variant actually ran. A cached task or a successful build with no discovered tests cannot establish fresh execution. Compare the focused and module results separately. See [execution and debugging](references/execution-and-debugging.md) for diagnostic checks.

## Reproduce the sample suite

Run `python3 tests/test_android.py` from this directory. The script copies the [sample Android library](tests/fixture/build.gradle) to a temporary directory, runs the focused Kotlin tests and the full suite, introduces a mapper defect in the copy and verifies recovery. It reads Gradle XML results and never edits the original fixture.

Use Python 3.9+, Gradle 8.14.3 on PATH or set GRADLE_BIN to its executable. Set ANDROID_HOME to an SDK with platform 31 and build tools 35.0.0. The sample targets JVM 17 and was exercised with JDK 21. Gradle may download missing dependencies from Google and Maven Central. These prerequisites apply to this exercise only. No emulator is needed.
