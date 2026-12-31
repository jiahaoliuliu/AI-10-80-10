# Runtime, isolation and evidence

Inspect wrapper scripts, module tasks, source sets, variant exclusions, runners and CI definitions. If safe, list module tasks with the repository wrapper and inspect task help. Match the runner's selection mechanism. JVM test filters and instrumentation runner arguments are different. Verify discovered test names in reports before widening the run.

- Use the JVM for real HTTP or serialization contracts without Android dependencies.
- Use existing Robolectric support for framework interactions it models faithfully. Check the configured SDK and database mode.
- Prefer instrumentation for platform SQLite, migrations or actual framework behavior. Match supported API level, ABI and app variant. Use a physical device for hardware or manufacturer behavior that an emulator cannot reproduce.
- Confirm the authorized test target before device changes. Ask when multiple plausible targets remain. Avoid broad resets, production identities and shared mutable state.

Allocate unique ports, files, databases, queue names and scopes. Register cleanup as resources are acquired, release in reverse dependency order and verify restoration. Preserve a cleanup failure alongside the original error. If isolation is impossible, stop and provide a safe alternative.

For permitted deferral, verify the CI trigger including draft status, selected revision, task, filters, device image and services. Compile or check discovery locally when possible. A missing job or excluded variant is a coverage gap. Record the expected job and pending cases separately from local results. Leave live monitoring to Step 6.
