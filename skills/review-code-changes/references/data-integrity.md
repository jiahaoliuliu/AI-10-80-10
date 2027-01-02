# Data integrity

Map authoritative records, replicas, caches and pending writes. State the invariant that should survive interruption. Check each failure point between updates and what a subsequent read or retry sees.

- Verify transaction scope across stores, uniqueness, duplicate delivery, ordering and reconciliation. A local transaction cannot establish what a remote service committed.
- Inspect key scope, invalidation and stale reads across identities. Check whether rollback can overwrite a newer successful update.
- Trace serialization round trips for precision, time units, nulls, missing fields and identifiers. Check representative boundary values.
- For migrations compare actual old data with new constraints, defaults and backfills. Consider partial completion, restart, mixed readers and rollback.

For suspected loss identify the original value, the operation that discards it and any recovery path. Distinguish recoverable lag from permanent loss.
