# Error handling and recovery

For each fallible boundary list what already happened, what the caller learns and what the next attempt will do. Compare rejected requests, ambiguous timeouts, partial success and cancellation.

- Follow an error through mapping, fallback and final state. A default value can misrepresent unavailable data as an empty result. Check whether stale success indicators or disabled controls survive failure.
- Locate retry ownership across layers. Check retry limits, deadlines, cancellation and repeated effects when a response was lost after success.
- Verify that cleanup runs on every exit and that a failed rollback leaves a detectable, recoverable state. Preserve the original failure when cleanup also fails.

For an optimistic update, determine whether the contract promises rollback, queued synchronization or an explicit pending state before recommending a remedy.
