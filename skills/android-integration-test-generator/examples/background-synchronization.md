# Retry background synchronization

**Request** — Check that an offline favorite sync retries once after a transient failure and persists one record.

**Illustrative output**

- **Arrange** — Use the isolated scheduler harness, unique work identity, a controlled transient failure followed by success and an empty test store.
- **Act** — Enqueue through the production scheduler, observe the retry and drive the next eligible attempt.
- **Assert** — Verify terminal success after two attempts and a single stored record.

Cancel any remaining owned work and close the store. If only direct worker invocation is available, report scheduling as unverified. A worker returning a retry result does not prove a second attempt ran.
