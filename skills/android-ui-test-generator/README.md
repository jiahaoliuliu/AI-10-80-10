# Android UI test generator

Use this [Android companion](SKILL.md) for instrumentation-specific decisions in Step 5. It can supplement the general UI workflow or run independently. Select the existing runner and the relevant device configuration.

See the [request](examples/input.md), [illustrative response](examples/output.md) and [behavioral cases](tests/scenarios.md).

## Install

Preview and install from the repository root.

```sh
python3 install.py android-ui-test-generator --agent codex --dry-run
python3 install.py android-ui-test-generator --agent codex --yes
```

Substitute `claude-code` for Claude Code. Add `ui-test-generator` before the Android skill name to include both. The interactive Step 5 install offers this companion when you choose the UI generator.

## Request a scenario

> Add independent tests for standard and premium export access. Verify missing configuration defaults to standard. Use a disposable debug emulator and keep evidence local.

Give the agent the acceptance criteria, screen, variant and execution limits. It inspects the existing stack, creates or extends focused cases, and can investigate flaky interactions. Read [screen interaction](references/screen-interaction.md) and [instrumentation diagnosis](references/instrumentation.md) for the decisions behind the report.

## Reproduce the sample

Run `python3 tests/test_android_ui.py -v` from this directory. Use Python 3.9+, Gradle 8.14.3 and adb on PATH, JDK 21, ANDROID_HOME pointing to an SDK with platform 31 and build tools 35.0.0, and ANDROID_SERIAL naming an unlocked disposable emulator. Gradle may fetch dependencies. The sample uses Espresso 3.7.0 and AndroidX JUnit 1.3.0. These versions apply only to the fixture.

The runner builds a temporary copy, refuses existing sample packages, installs two APKs, runs one focused method and the three-case suite, then uninstalls both. The focused case counts once in the suite. Check the [instrumentation source](tests/fixture/src/androidTest/java/sample/dashboard/DashboardTest.java) for the exact assertions. This Views fixture does not exercise Compose, system dialogs or release builds.
