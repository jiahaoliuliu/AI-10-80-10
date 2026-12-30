# Example requests

1. A pricing fix changes only the free-shipping boundary. The current unit suite verifies values immediately below, at and above the threshold. All pass. No other risks or sign-offs apply.
2. The same unit suite passes, but a required persistence job for this revision is queued and selects the changed case. The retry contract lacks an automated check.
3. The loading transition meets the timing budget and screenshot comparison. AC3 also requires the transition to feel natural. Return a concise PR checklist.
4. A recovery command correctly rejects an expired token. Automated tests verify the error and exit code. AC4 requires an operator to understand how to recover without consulting documentation. Return a detailed plan.
5. A mandatory duplicate-payment regression failed on the current revision. An operator reports that one payment succeeded during a walkthrough. Decide whether to repeat the walkthrough.
6. A report shows a pass on the previous revision. The retry logic changed afterwards. The current CI job excludes this module. Decide what can be claimed.
7. AC7 requires a new operator to assess a warning for clarity. This is a mandatory P3 check for review readiness. The copy and display assertions passed. The training environment is unavailable.
