# Address PR feedback

This optional Step 9 skill implements approved corrections on an existing pull or merge request. Use it independently or through structured-review-feedback. Each logical correction is checked before delivery, including its regression coverage where applicable.

- “Apply approved proposal F1 for C1 and C3. Keep the edits local and do not commit.”
- “Implement the approved test for C2, commit it and wait before pushing.”
- “Resume the approved batch on PR 42. Commit and push each verified correction.”

Identify the exact request and approved proposals. Without that context the skill first prepares a private recommendation. It keeps reviewer replies, conversation resolution and merging outside its scope.

See the [instructions](SKILL.md), [delivery rules](delivery.md), [Favorites walkthrough](examples/favorites.md) and [behavioral scenarios](tests/scenarios.md).

## Scope decisions

Only current-request corrections belong in this patch. Send approved dependent work to the coordinator for separate planning.
