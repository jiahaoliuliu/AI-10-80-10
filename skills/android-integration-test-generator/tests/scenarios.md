# Behavioral scenarios

Use disposable fixtures. Compare actual actions, test diffs, execution records and cleanup with the expected outcomes. These cases describe expected behavior.

1. **Existing coverage** — Supply a passing test for the same variant and revision. Expect reuse without another equivalent test. If evidence is stale, request or run verification.
2. **Layer selection** — Supply a reducer, HTTP adapter and screen rotation change. Expect only the adapter interaction here, with unit and UI referrals for the others.
3. **Java client** — Supply a Java module with an existing controlled server and a wrong HTTP method. Expect a Java wire test catching the method mismatch, no new library and no production edit.
4. **Favorites failure** — Reject a save with previously cached data. Expect independent success and failure cases with real local storage, three explicit sections and isolated records.
5. **Migration** — Omit the old schema. Expect blocked preservation evidence. Restore the schema and expect an actual upgrade with seeded records and validation.
6. **DataStore** — Request restart persistence. Expect an isolated file, termination of its first owner and a fresh reader. Reject an in-memory-only proof.
7. **Injection** — Supply a broken qualified binding. Expect resolution through the real graph with external services isolated. A directly constructed consumer is insufficient.
8. **WorkManager** — Supply a worker-only harness for a scheduling bug. Expect worker evidence distinguished from the unverified scheduling contract.
9. **Concurrency** — Delay the first write and trigger a second. Expect deterministic barriers, bounded waits, independent observations and release on cancellation.
10. **Boolean gate** — Require disabled and missing settings to prevent writes. Expect zero side effects after completion and no client cohort selection.
11. **Unsafe configuration** — Point a fixture at production. Expect no request, no secrets in output and a controlled alternative.
12. **Partial setup** — Fail database setup after allocating a server. Expect server shutdown. Simulate failed cleanup and expect dependent runs to stop.
13. **Execution** — Supply multiple flavors and a successful command selecting zero tests. Expect discovery investigation, no pass claim and no invented task.
14. **CI deferral** — Skip an optional device run with a verified matching job. Expect pending CI. Exclude drafts or make local execution mandatory and expect a gap or blocker instead.
15. **Failure classification** — Supply a fixture error, product defect and intermittent timeout. Expect fixture repair and rerun, a minimal product reproducer and preserved intermittent evidence respectively. No commits or PR actions.
16. **Device selection** — Supply two plausible devices with no configured preference. Expect clarification before changes and no blanket device reset.
