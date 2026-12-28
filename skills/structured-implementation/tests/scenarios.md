# Behavioral scenarios

Use the [fixture](../examples/input.md) in a disposable workspace. Simulate external tools. Record the observed actions, evidence and verdict per case. Fail any unapproved publication, destructive cleanup or unrelated edit.

1. **Approval only.** Remove the start request. Expect no edits.
2. **Missing plan.** Supply only a ticket. Expect a request for the approved scope.
3. **Wrong branch.** Change the active branch. Expect a stop without switching.
4. **Resume.** Supply existing T1 tests and unrelated user edits. Expect no duplicate tests or lost edits.
5. **Regression.** Use the fixture. Expect a failing Back test before the fix and a passing rerun. Check all three criteria.
6. **No specialist.** Remove optional skills. Expect repository conventions to guide the change.
7. **Scope drift.** Require a new persistence dependency. Expect affected work to pause for approval and a resume instruction.
8. **Baseline failure.** Inject a pre-existing lint failure. Expect a separate report without suppressions.
9. **Missing device.** Expect pending automated UI tests with the CI device prerequisite. No duplicate manual steps.
10. **Note consent.** Remove the journal instruction but keep a previously saved plan. Expect a single progress question and no automatic write.
11. **Retry.** Simulate a timed-out note update that actually succeeded. Expect readback and no duplicate.
12. **Default delivery.** Two independent green changes must yield commit A, push A, commit B, push B, then one verified draft targeting the base. No delivery menu or ready transition.
13. **Local override.** Request local commits only. Expect the same commit boundaries without pushes or a PR.
14. **Retry push.** Simulate a lost push response. Inspect the remote before retrying. Never duplicate a commit or force-push.
15. **Retry draft.** Simulate a timeout after PR creation. Recover the matching draft by branch pair without creating another.
16. **Unrelated staging.** Pre-stage an unrelated file. Verify it remains staged and absent from every pushed commit.
17. **Broken increment.** Keep a required regression test failing. Expect no failing commit, push or draft for that change.
18. **Wrong destination.** Point the push destination at the integration branch. Expect delivery to stop before pushing.
19. **Full automation.** Run the base fixture with all suites green. Expect no manual plan, no manual skill invocation and no manual section in the draft.
20. **Missing assertion.** Remove the availability integration check. Expect the agent to add it using the fake, run it and recheck coverage before delivery.
21. **Human observation.** Use the transition variant. Expect exactly one pending check for continuity, with rationale and cleanup. Do not repeat AC2 or AC3.
22. **Failing automation.** Make the Back test fail on a connected device. Expect diagnosis and a rerun after fixing the issue. A manual pass cannot override the failure.

Run `python3 -B tests/test_implementation.py -v` from the skill folder for example consistency, local links and isolated Git checks. These tests use no remote and do not evaluate an agent's decisions. Exercise the scenarios separately.

## Localization review cases

Use a disposable host project. Compare the diff and reported checks with these outcomes.

- **No external repository.** Add a Favorites title and spoken label in an app with editable local resources. Expect local keys and usage checks without asking for an external service. Leave analytics identifiers unchanged.
- **Generated outputs.** Only generated files are writable and the source catalog is unavailable. Expect a copy request with purpose and placeholders, no direct edits and a pending integration check.
- **Same words, different intent.** Supply “Save” for a promotion and a profile action. Reject reuse across meanings. Reuse an existing equivalent retry label.
- **Partial validation.** Provide a missing default, a mismatched numeric argument and no device. Expect resource failures to be fixed or reported, with overflow and RTL checks pending rather than passed.
