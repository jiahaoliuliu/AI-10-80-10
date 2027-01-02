# Prepare a pull request for external review

Use Step 8 after the developer has reviewed the exact change in Step 7. The coordinator works with pull requests and merge requests. It uses existing provider access and can prepare manual actions if tools are missing.

| Request | Outcome |
|---|---|
| Is this PR ready for review? | A private snapshot of checks, blockers and proposed reviewers |
| Prepare the PR and show me what would change | A preview that leaves the PR in draft |
| Mark this approved PR ready and request the required reviewers | A verified transition within your permissions, followed by any additional CI checks and outstanding invitations |

Internal approval and permission to notify reviewers are separate. A host may automatically notify owners as soon as the draft becomes ready. The coordinator checks for this before acting. A failed check after the transition can leave the PR ready on the host while Step 8 is blocked.

Assignee and issue changes depend on confirmed mappings and authority. Existing reviewers, assignments and human edits are preserved. Optional task notes reuse the existing entry. A changed comparison returns to Step 7. Step 9 handles feedback.

See the [instructions](SKILL.md), [routing and CI rules](references.md), [worked example](examples/favorites.md) and [behavioral scenarios](tests/scenarios.md).

## What goes into my task note?

As soon as the host confirms readiness, Step 8 can add **Final implementation** alongside the approved plan. It explains what changed, why, where the implementation differs from the plan and how it was tested. Pending checks are labeled separately. The same section is refreshed as review requests and checks settle. Enable automatic updates, disable them or leave the preference unset to be asked once. See the [note procedure](references.md#final-implementation-note).
