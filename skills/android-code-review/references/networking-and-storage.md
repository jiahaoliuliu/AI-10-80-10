# Networking and storage

Trace a mutation across UI, local state, queue, transport, server and cache. Identify the approved invariant. One request, one server write and one displayed item are different claims.

- Check timeout, cancellation, transport failure, application errors, empty responses, serialization and partial success. Follow the mapping to user feedback and retry eligibility. Identify stacked client, worker and UI retries.
- Trace a lost acknowledgement, concurrent taps, rapid account changes, offline edits and reconnect. Identify stable operation identity, retry bounds, ordering, deduplication and reconciliation. Compare server-side effects with request counts. Do not assume a server contract without evidence.
- Check cache keys, invalidation, stale reads, conflicting local and remote versions and cross-account isolation. Verify what remains after cancellation, restart, sign-out and disabled rollout.
- For Room compare supported prior schemas, migration paths, defaults, constraints, indexes and preservation of existing rows. Look for unintended destructive fallback. For DataStore check read-modify-write consistency, migration ownership, concurrent updates and corrupt or unreadable values.
- Check serialization compatibility with previously persisted data and independently updated services. Trace transaction boundaries, interrupted writes and recovery after partial completion.

Ask for boundary-specific evidence. For an upgrade, use a populated prior database, verify retained records after opening, then check subsequent writes. A mocked repository cannot establish migration safety.

For a write that can outlive a session, pause after reading A, clear A on logout, and resume before and after B signs in. Separately cancel the writer or interrupt the process during logout. Reopen the store and check that neither cached nor durable A data resurfaces, B’s values remain intact and stale work cannot write into the new session.
