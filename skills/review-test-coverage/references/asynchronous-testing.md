# Check asynchronous observations

Reconstruct the timeline from observer registration through trigger, intermediate state, completion and cleanup. Check the owner of the clock, work and error propagation. Verify that the test waits for the relevant event and fails if it never happens. A sleep or idle unrelated queue cannot prove completion.

For pending behavior hold a response before the trigger, observe pending state, then release it. For replacement request A then B, complete B then A and check the final observer. For cancellation check absence of later effects after controlled completion and verify released resources. Confirm background exceptions reach the test.
