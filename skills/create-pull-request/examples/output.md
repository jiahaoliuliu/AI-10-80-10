# Simulated response

**Verified draft [#42](https://example.invalid/team/reports/pulls/42) · Prevent duplicate exports in one tab**

The creation call timed out. A fresh lookup confirmed the draft, so I reused it without submitting again.

- Source is team/reports fix/export at abc1234, matching the tested revision.
- Target is team/reports release/2 at def5678.
- The title, body and changed file match the proposal. No push, assignment or label changes.
- Required local checks passed. The retry-after-rejection case awaits the queued export-ui job.

Next, Step 6 can monitor the job and verify that the deferred case ran on abc1234.
