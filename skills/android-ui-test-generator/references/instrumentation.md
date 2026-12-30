# Instrumentation diagnosis

Find the application ID, test ID, runner, source set, variant, filters and target serial. Verify the selected emulator is booted and unlocked. Use a disposable device. Never overwrite an existing application on a shared device.

Separate compilation, APK installation, runner initialization, test discovery, assertions and cleanup. Inspect instrumentation output even when the shell exits successfully. Verify the expected number of tests ran. Zero tests, ignored cases and filtered-out classes do not prove coverage.

If input injection fails before an action, check the device API and runner compatibility before changing selectors. Preserve the first failure. Reproduce in a controlled environment and rerun after correcting the cause. Never suppress the problem with retries, extra taps or broader timeouts.

When execution is deferred, confirm the CI job selects this exact variant and test class and supports the required environment. A local failure remains visible. Report evidence by revision and environment, distinguishing focused cases from suite totals. Redact device identifiers, user data and tokens in shared reports.
