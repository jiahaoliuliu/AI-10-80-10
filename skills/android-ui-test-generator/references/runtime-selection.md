# Choosing a UI runtime

## Check the project first

Trace the journey to its module and variant. Inspect build files, version catalogs, test source sets, resource inclusion, manifest, AndroidX test dependencies, JUnit rules, Robolectric properties and per-test SDK or qualifier overrides. Check the JDK, resolved simulated SDK, supported APIs, graphics and looper modes where relevant. Match maintained examples and CI. The presence of a library or a shared AndroidJUnit4 runner alone does not establish a working JVM harness.

## Select by behavior

- Prefer an existing compatible Robolectric test for visible app behavior. For Compose, confirm the host activity, resources, rule and semantics support. For Views, exercise Espresso actions and matchers. For a hybrid journey, verify both parts can run together. If either part cannot, use instrumentation for the whole interaction.
- Use an emulator for real OS dialogs, system input, unsupported rendering or APIs that shadows cannot faithfully reproduce. Use a physical device for required hardware or vendor behavior. Simulated activity recreation alone proves neither orientation-specific layout nor process recovery.
- Keep a second execution only for a named difference or mandatory matrix. For example, keep a local save confirmation and a separate device check for a system permission dialog. Avoid copying identical tests between source sets.
- If support is missing, use existing compatible instrumentation within the requested scope. If device execution is forbidden or unavailable, verify an eligible CI route or report a blocker. Present proposed setup changes for approval. Never silently edit builds, download new tools or switch a failed check to another runner to claim success.

## Execute and reconcile

Discover tasks and selectors from the build. For the sample, run `gradle testDebugUnitTest --tests sample.dashboard.DashboardRecreationTest` from a disposable fixture copy. For a device, use the configured instrumentation runner and its class filters. No device discovery is needed for a JVM-only run.

Check report freshness, test identity, SDK, failures and skips. Separate missing resources, SDK resolution and shadow incompatibility from assertion failures. For a suspected simulation limitation, record the original result, identify the unsupported behavior and verify on an authorized device if possible. A passing device result does not clear a required JVM failure.

Report the scenario, runtime, variant, API, command, actual count and remaining uncertainty. A task name containing UnitTest does not turn a rendered interaction into a unit test. For CI-only cases verify that the job actually selects this source set and runtime. Keep unexecuted cases pending only with matching configuration.
