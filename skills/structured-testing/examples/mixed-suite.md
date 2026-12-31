# A Gradle task with three kinds of tests

## Request

Validate the debug Favorites change locally. The required JVM task includes the new Robolectric check. No extra device runs are requested. Verify whether an optional OS dialog test can run in CI.

## Illustrative report

For this revision, the focused save confirmation passed once. The full `testDebugUnitTest` report then included the same method. The table shows the final run only.

| Case | Level | Runtime | Result |
| --- | --- | --- | --- |
| Reject a duplicate tap in the reducer | Unit | JVM | Passed |
| Verify the HTTP request at a controlled server | Integration | JVM | Passed |
| Tap the heart and observe Saved | UI | Robolectric API 31 | Passed |

**Total** 3 distinct local cases. The focused result and the task total add no extra cases. Device execution remains separate.

The OS dialog needs instrumentation. The configured draft job targets the debug test APK, selects the dialog class and provides an API 35 emulator. Record this separate UI case as pending CI. If the job excludes it, report a coverage gap. No PR or live CI action is implied.
