# Verify what actually ran

Match test identifier and parameters to the source revision, module, suite, configuration, runtime, filters, shards and results. For a merge build check both parents and the tested tree. Keep local-only edits distinct. Reconcile expected cases with actual counts and missing artifacts. A build or green job alone cannot establish case execution.

Record each relevant run as **Passed**, **Failed**, **Skipped**, **Pending**, **Unverified** or **Not run**. Use Skipped for explicit exclusions, Pending for known queued or active work, Not run for confirmed non-execution and Unverified for missing or stale proof. A zero-test selection gives no passing cases. Mark the status of an absent test as Not run only when its absence is established.

Keep retry history, quarantine, configuration differences and conflicting outcomes visible. Separate assertion failures from environment failures. Report which claim remains unresolved and which artifact Step 6 should retrieve. Never start or poll jobs.
