# Background work

Identify whether the risk is enqueue policy, scheduler behavior or the worker's effects. Direct worker invocation covers the worker body only. For scheduling, use the project's isolated WorkManager test initialization, real enqueue path and test driver when supported. Avoid initializing a second scheduler in the same process.

Use unique work identities per case. For replacement or deduplication, intentionally reuse the same identity within the case. Verify the precondition before releasing controlled constraints or delays. Observe work state and the expected effect with bounded waits. For retries, inject a transient failure, drive the next eligible attempt and check for duplicate writes. Separate permanent failures from retryable ones.

Cancel and await only owned work before closing resources. Never clear unrelated queues. Report unsupported device-specific scheduling behavior separately.
