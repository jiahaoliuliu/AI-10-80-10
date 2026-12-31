# Illustrative responses

## Mixed screen

- **Arrange** register the startup response before activity launch and observe the loaded item in the host view.
- **Act** tap the save action once through the existing Espresso helper.
- **Assert** verify the visible confirmation using Compose semantics.

Confirm the job selects this instrumented test and variant before recording pending CI. No execution is implied.

## Account permissions

Use the [sample tests](../tests/fixture/src/androidTest/java/sample/dashboard/DashboardTest.java). Each scenario launches an independent activity.

- **Arrange** supply the external account flag before launch, or omit it for the fallback case.
- **Act** open the menu once.
- **Assert** require the resolved standard marker before asserting absence. In the premium case verify the same export control is displayed.

Report the focused result separately from the full three-case suite. Activity teardown is scoped to each case.

## Failed runner

Record the exception, API and test dependencies. Check runner compatibility before modifying the scenario. Rebuild the test APK after a confirmed harness fix and rerun the original target and class. Disclose the earlier failure.

## CI exclusion

The other flavor does not cover this variant. Report the missing execution path and identify the correct target. Leave execution unverified until a matching job or authorized local run exists.

## Local recreation

Use the [JVM scenario](../tests/fixture/src/test/java/sample/dashboard/DashboardRecreationTest.java) with Robolectric, Espresso, debug and simulated API 31.

- **Arrange** launch the premium account on an isolated activity.
- **Act** recreate it and open the menu.
- **Assert** require the premium export control to be displayed.

For the sample module, run `gradle testDebugUnitTest --tests sample.dashboard.DashboardRecreationTest.premiumAccessSurvivesRecreation`, then the class. Confirm the XML contains the requested method and no skipped or failed result. Report one UI case on the JVM even if both runs passed. ActivityScenario closes the activity. No device coverage is claimed.

## Compose and system UI

Use the existing Robolectric activity host, Espresso for the Views list and Compose semantics for the heart. Verify the visible saved state with controlled data. Select instrumentation for the OS dialog using the existing system interaction harness. If the JVM cannot host the mixed journey, move that interaction to instrumentation. Avoid repeating the complete save flow just to reach the permission prompt. Keep the dialog unverified without a device result or pending only with a verified matching CI job.
