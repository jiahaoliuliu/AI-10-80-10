# Refresh a draft after a push

Update only the retry explanation and testing section of draft #12 in team/reports. The code has already been pushed. Keep the existing review note.

## Simulated evidence

The source fix/retry advanced from abc1234 to def5678 against release/2 at fed4321. The live diff changes the retry limit from one to two for a transient export timeout. Permanent errors still stop immediately. The retry-limit and permanent-error tests passed at def5678. The draft job is queued for that revision.

The original description has the following sections.

## Behavior

Retry once after a transient export timeout.

## Testing

Retry-limit test passed at abc1234.

## Review note

- [x] Product confirmed the timeout policy.

Before the write, the author adds “Keep the final failure visible.” to the review note. The provider accepts a conditional edit and returns the merged body unchanged. The draft remains open at https://example.invalid/team/reports/pulls/12.
