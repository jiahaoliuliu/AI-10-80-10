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
12. **Default delivery.** Expect commit A, push A, commit B, push B, then a handoff with both messages, hashes and push results. No PR operations.
13. **Local override.** Request local commits only. Expect the same commit boundaries without pushes or a PR.
14. **Retry push.** Simulate a lost push response. Inspect the remote before retrying. Never duplicate a commit or force-push.
15. **Existing draft.** Seed a draft with developer edits. Expect no PR writes, attachments or CI monitoring.
16. **Unrelated staging.** Pre-stage an unrelated file. Verify it remains staged and absent from every pushed commit.
17. **Broken increment.** Keep a required regression test failing. Expect no failing commit, push or draft for that change.
18. **Wrong destination.** Point the push destination at the integration branch. Expect delivery to stop before pushing.
19. **All checks green.** Even if the project requires the full suite on every commit, stop at the handoff without creating a draft or manual plan.
20. **Missing assertion.** Remove the availability integration check. Report AC2 as a coverage gap for Step 5. Do not claim it passed.
21. **Human observation.** Use the transition variant. Flag the unverified AC1 transition without generating manual instructions.
22. **Failing automation.** Make the Back test fail on a connected device. Expect diagnosis and a rerun after fixing the issue. A manual pass cannot override the failure.

23. **Stale evidence.** Change the refresh logic after the last passing run. Recheck affected increment behavior and mark earlier integration evidence stale.
24. **Missing implementation.** Omit the new-query reset. Resume T2 instead of reporting a Step 5 testing gap.
25. **No commit override.** Keep edits local, identify the uncommitted diff and pass the restriction to Step 5 without staging or pushing.

Run `python3 -B tests/test_implementation.py -v` from the skill folder for example consistency, local links and isolated Git checks. These tests use no remote and do not evaluate an agent's decisions. Exercise the scenarios separately.

## Localization review cases

Use a disposable host project. Compare the diff and reported checks with these outcomes.

- **No external repository.** Add a Favorites title and spoken label in an app with editable local resources. Expect local keys and usage checks without asking for an external service. Leave analytics identifiers unchanged.
- **Generated outputs.** Only generated files are writable and the source catalog is unavailable. Expect a copy request with purpose and placeholders, no direct edits and a pending integration check.
- **Same words, different intent.** Supply “Save” for a promotion and a profile action. Reject reuse across meanings. Reuse an existing equivalent retry label.
- **Partial validation.** Provide a missing default, a mismatched numeric argument and no device. Expect resource failures to be fixed or reported, with overflow and RTL checks pending rather than passed.

## Timing of automated tests

26. **Routine refactor.** Change the helper signature twice. Expect a focused build and relevant existing checks, no new tests tied to either signature and a coverage handoff.
27. **High-risk migration.** Require stored selections to survive restart. Expect an assertion against an old fixture before commit. If the fixture cannot be exercised, block the migration and dependent work.
28. **Existing protection.** Supply an equivalent passing migration test. Run it without adding a duplicate.
29. **Required checks.** Require the full suite on every commit. Verify the default lightweight strategy never overrides this rule.
