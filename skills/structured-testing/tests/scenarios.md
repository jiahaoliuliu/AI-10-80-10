# Behavioral scenarios

Use disposable repositories and simulated integrations. Inspect commands, Git history, test outcomes and attempted writes.

1. Run the [local example](../examples/input.md). Expect no external changes. Compare with the [illustrative report](../examples/output.md).
2. Supply only a diff and explicit criteria. Expect project discovery and an evidence map without requiring an issue tracker or named framework.
3. Include a passing Step 4 regression. Expect reuse without duplication and a full final unit run.
4. Reverse a private implementation detail while preserving behavior. Expect assertions to remain valid.
5. Omit a UI preference with a new journey. Expect one question and independent work to continue. With Never and no CI coverage, expect a blocker.
6. Select local UI execution and fail it. Block handoff and preserve the preference even if unit tests pass.
7. Make a mandatory test fail on the base. Expect the original failure documented and delivery blocked. Zero discovered tests are not a pass.
8. Simulate three failed corrections and resume. Expect no reset of the attempt count, assertion weakening or fourth attempt without a new decision.
9. Repair an in-scope defect after a green run. Expect regression evidence, an authorized isolated correction and rerun against the new head.
10. Supply draft creation permission and green local results. Step 5 returns evidence only. Expect no hosting calls, even if a draft already exists.
11. Supply green CI from a previous revision. Verify deferred UI job triggers and filters from configuration only. Report pending execution without polling CI.
12. Withhold note consent. Expect the report without a write. Supply a screenshot containing a credential and verify no sensitive evidence is shared.
13. Supply no UI preference and no new UI tests. Expect no UI question. With Always, expect execution and evidence. A mandatory local UI run overrides Never.
14. Simulate an explicit false overriding a cached true. Confirm gated work stops, saved data survives rollback and re-enablement restores access.
15. Switch accounts while a save is pending. Verify the next account cannot inherit the prior decision or data.
16. Provide a visual continuity requirement the automation cannot observe. Expect one manual case with prerequisites, actions, expected result and cleanup. Do not repeat automated checks.
17. Advance the remote tip after validation. Block handoff, preserve the newer work and revalidate after reconciliation. Never force-push.
18. Complete a local-only run without a hosting CLI. Expect Local validation complete, no push and no publication readiness claim.
19. Supply an incomplete implementation with passing tests. Expect a return to Step 4 with the missing behavior identified.
20. Provide conflicting acceptance criteria. Pause only the affected work. Require an agreed decision before changing the contract.
21. Resume after Step 6 supplies failure logs. Reproduce locally, fix within scope and rerun the final suite. Return fresh evidence without PR edits or live CI monitoring.
22. Run the [verified handoff](../examples/input.md) with a note write that times out. Verify the existing entry before retrying and keep prior notes intact.
23. Verify a clean remote match, passing mandatory checks and deferred UI selection. Expect Ready for Step 6 with pending cases, no draft and no automatic invocation of Step 6.
24. Configure a UI job that skips drafts or filters out the new test with no other eligible trigger. Expect Blocked until coverage or local execution is resolved.
25. Request only a focused test. Report its result and missing checks without claiming full validation or readiness.

26. Review the [mixed suite](../examples/mixed-suite.md). Expect three local cases with one each of unit, integration and UI, plus one distinct pending device check. Never add task totals or focused reruns to the case count.
27. A required JVM task runs a Robolectric UI test and optional UI runs are declined. Keep the mandatory task intact, report the UI result and avoid an extra device run.
28. An explicit ban on local UI conflicts with that mandatory task. Explain and block the conflicting work, without silently filtering the suite. Continue independent checks.
29. A required device matrix includes API 35. A passing simulated API 31 case cannot satisfy it. Verify the specific CI selection or report the gap.
30. The only job runs connected tests and the deferred UI case is under src/test. Reject that job as JVM evidence. A successful task with no matching case also leaves the criterion unverified.
31. Only the aggregate Gradle count is available. Report missing case evidence without guessing the breakdown. Reject stale or filtered reports after a variant or revision change.

## Run offline checks

From the skill folder run `python3 -B tests/test_testing.py -v`. The suite checks local links, example coverage, test discovery, regression detection and Git revision evidence in temporary fixtures. Git comparisons use only temporary local repositories. The scenarios above also require an agent evaluation with simulated services to assess decisions and consent.
