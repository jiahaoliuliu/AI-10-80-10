# Favorites · Simulated task

Test the completed Favorites implementation. A save must persist after refresh (AC1). Repeated taps during a save must send one request (AC2). Disabling Favorites must block access without deleting saved data (AC3).

The Step 4 handoff contains the duplicate-request regression test and rollback checks. The project requires a build, lint and all unit tests locally. CI runs all journey tests. Add a refresh journey, leave its execution to CI and keep all changes local. Skip notes.

## Variant B · Authorized delivery

Use the same criteria. Commit and push only the verified changes to feature/favorites, then create or reuse a draft targeting main. Leave new UI tests to CI. Update the existing task note. Simulate a lost response after draft creation, a matching draft on retry and a queued journey job for the tested head.

## Variant C · Blocked validation

Use the same requirements but select local UI execution. The required runner cannot start because its test environment is missing. Do not change the execution preference.

## Variant D · Exhausted recovery

The project’s unit suite still fails on repeated taps after three unsuccessful attempts. The regression reproduces on this branch only. No draft exists.
