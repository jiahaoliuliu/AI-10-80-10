# Testing and evidence

Use existing reports and tests. The four optional Step 5 skills below describe testing approaches. Consult an installed skill as reference when useful, without invoking its generation or execution workflow. If absent, use these criteria directly. Return proposed checks to the caller.

| Claim | Appropriate evidence | Related skill |
| --- | --- | --- |
| Reducers, ViewModels, retry decisions, coroutine ordering | Isolated JVM tests with controlled time, dependencies and responses | android-unit-test-generator |
| Database upgrades, queue behavior, repository writes, network contracts | Integration evidence exercising the actual boundary under review | android-integration-test-generator |
| Compose, Views, mixed screens, navigation and recreation | JVM UI tests with Robolectric or instrumented tests on relevant devices | android-ui-test-generator |
| Remaining user experience or hardware gaps | Focused manual checks with setup, action, expected result and evidence | android-manual-test-plan |

When android-test-coverage-review is participating, share the affected behavior, configuration risks and available evidence with the coordinator. Reuse its test analysis and report any distinct implementation issue. Retain the checks below when it is absent.

## Inspect coverage

1. Match the revision, module, variant, runner, filters, executed cases and results to the claim. Check skipped tests, reruns, missing suites and mismatched artifacts. A passing job alone cannot establish that a specific test ran.
2. Check Arrange, Act and Assert, independent setup and cleanup, meaningful failures and observable assertions. Identify what production defect would make each test fail. Flag over-mocking, shared state, timing sleeps and retry-only success. Prefer controlled responses and explicit synchronization.
3. Classify Robolectric by the behavior tested. A JVM screen recreation assertion is UI evidence. Never infer process restoration, actual TalkBack speech, release packaging or device-specific behavior from that result.
4. Choose the smallest relevant configuration set based on changed behavior. Consider min and target SDK, supported OS versions around API differences, phone or tablet size, orientation, theme, font scale, locale, flavor, build type, feature state and network conditions. Explain why a specific combination matters. Avoid a full matrix for unrelated logic.
5. Where platform behavior matters, request instrumented evidence for the relevant emulator or device. Recommend a manual check only for remaining gaps. Tell the caller which evidence would resolve each question. Missing coverage, a reproduced failure and a possible failure are separate findings.

For example, after a save starts, hold the response, rotate and verify pending UI and request count. Release the response and verify completion. To cover process recovery, separately restore after the server committed but the client lost confirmation. Compare both outgoing requests and stored records against the agreed requirement.
