# Favorites review request

## Input

> Run Step 8 for PR 42. I approved base a12 and head b34 in Step 7. Mark it ready, move TASK-42 to In Review and request the required reviewers. Leave the assignee and notes alone.

The live comparison matches. There are no conflicts or blockers. The description includes the corrected rollback, the toggle-off image matches the latest layout and required draft checks passed. Policy adds the component team automatically. A required accessibility check starts on readiness.

## Example output after verification

- PR 42 is open for review at a12 → b34. Step 7 approval still applies.
- The component team was automatically requested. No manual invitation was needed.
- TASK-42 is In Review. Assignee and notes are unchanged.
- The accessibility check passed on the current revision. All required checks are green.
- **Ready for Step 9.** Monitor the existing review thread.

## If the accessibility check fails

**Blocked.** PR 42 remains ready, the team has already been notified and TASK-42 is In Review. The test identified a missing accessible label. Hold further invitations. Route the fix through Steps 4–7 and recheck approval before resuming. Do not retry the assertion as an infrastructure failure.

## Alternative with notes enabled

Replace “Leave the assignee and notes alone” with “Keep the assignee and update the existing TASK-42 note.” Assume the verified diff and test evidence support the following entry at readiness.

- **Final implementation** · TASK-42 · [PR 42](https://example.org/project/pulls/42) · a12 → b34
  - The heart updates immediately. If the server rejects the save, the store restores the previous state unless a newer save superseded it.
  - During review, we corrected the disabled toggle layout so the hidden heart leaves no empty space. The approved scope is unchanged.
  - The regression test reopens the store after a rejected save. It failed before the fix and passed afterward.
  - **Review status** · Ready for review. The component team was requested automatically. Accessibility CI is pending. Next, verify that check and the ticket transition.

After verification, update the status line in place to show that accessibility CI passed, TASK-42 is In Review and the next step is monitoring feedback.
