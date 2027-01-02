# Favorites and late save failures

This simulated request is a variant of the Favorites example. Here the current implementation restores the previous value on every save failure. The accepted requirement is that the latest tap wins.

## Input

> On PR 42, approve F1 for C1 and C5 with C2’s regression test. Preserve the revision tracking. Reject C3’s request to remove it. Defer C4’s cross-device sync. Commit and push the verified fix. Do not post replies.

## Walkthrough

Verify the current comparison and comments. C1 and C5 report the same stale rollback. C2 covers the same behavior. Group them into F1.

- **Arrange** — Start with Favorites off and control completion order for three saves.
- **Act** — Tap on, off, on. Let saves two and three succeed, then reject save one.
- **Assert** — Favorites must stay on. Unconditional rollback restores off. Two taps could hide the bug because the last choice would match the original value.

First demonstrate the failing check. Only let a failed save restore the prior value if it still owns the latest revision. Recheck the three-tap case and confirm that a single failed save still rolls back. Run the affected suite and inspect the combined diff.

## Illustrative private handoff

| IDs | Outcome | Evidence |
|---|---|---|
| C1, C2, C5 | F1 implemented together | Regression failed before and passed after. Single failure and affected suite passed. One commit D verified on PR 42. |
| C3 | Rejected | Revision tracking preserved. |
| C4 | Deferred | No synchronization changes. |

Commit message — Prevent stale save failures from undoing newer favorites

Remote checks on D and developer sign-off on the updated comparison are pending. No reply posted or conversation resolved.

## Additional sync request

In a separate variant, the developer explicitly reopens deferred sync work and chooses a stack. Apply F1 on the parent. Route C7 sync to the coordinator with the verified parent source revision and store dependency. Keep sync code out of the parent commit.
