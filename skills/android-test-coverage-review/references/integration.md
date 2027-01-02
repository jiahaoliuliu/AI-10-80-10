# Android integration boundaries

Identify what is real between the trigger and asserted effect. Verify dependency injection actually selects the intended implementation. A stubbed transport can exercise a real repository and serializer. A mocked repository cannot establish persistence.

- For Room or other stores check initial rows, user scope, transaction completion and independent readback. A memory-only round trip cannot prove reopen durability. For upgrades inspect the genuine old schema, representative rows, migration path and post-upgrade values.
- For network changes trace request matching, response decoding, retries, cancellation and errors. A rejection and an ambiguous timeout need different fixtures. Verify the count of externally observed effects and the resulting stored state.
- For queued work inspect constraints, unique work identity, restarts, repeat delivery and disabled gates at execution. A direct worker call cannot establish scheduler behavior.

Check reset of files, databases, preferences, queues and request histories between cases. Recommend a smaller real boundary when broad setup obscures the failing contract.
