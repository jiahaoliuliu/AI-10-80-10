# Contracts and compatibility

Identify producers, consumers and the supported upgrade order. Check direct callers, persisted messages, background jobs and independently deployed clients when relevant.

Compare old reader with new writer and new reader with old writer. Exercise the reasoning with one representative payload. Inspect unknown values, omitted versus explicit null, field defaults, enum expansion, units, ordering, pagination and error semantics.

A new optional field may still break a strict reader. A matching signature can conceal a changed side effect. Check actual parsing, adapters and version negotiation before reporting either. Include rollback to a supported earlier version and distinguish approved breaking changes from accidental incompatibility.
