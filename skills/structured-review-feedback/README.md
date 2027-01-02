# Monitor and address PR feedback

Step 9 starts with an existing request prepared for peer review. It ends with a verified decision about whether Step 10 can start. It never merges.

| Ask | Expected behavior |
|---|---|
| What is blocking PR 42? | One private assessment with evidence. |
| Watch PR 42 for two hours. | Read-only checks and alerts. No edits, even for simple conflicts. |
| Run full Step 9 for PR 42. Allow ordinary pushes. Ask before resolving conflicts. | Check each comment, request decisions by ID and validate approved work. Wait for conflict approval. |
| Approve corrections 1 and 4. Draft replies for 2 and 3. | Implement only the named proposals. Show drafts privately. |
| Post the exact replies R2 and R3. | Verify and post those previews once if still applicable. Leave conversations open. |

Use an authenticated provider integration for live status. Without one, request a manual checklist. A background watch needs persistent execution. The default watch lasts up to seven days without renewal. Check every five minutes during CI or discussion, every 30 minutes while waiting and hourly outside known working hours. Events trigger immediate checks when available. The optional monitor-pr-feedback helper only observes. The optional analyze-pr-feedback helper checks each claim and proposed fix separately and returns private findings. The optional address-pr-feedback helper implements approved corrections, validates each before delivery and maps comment IDs to commits. The optional reply-to-pr-comments helper previews exact responses, verifies stacked PR references and publishes only approved versions. The coordinator works without companion skills. Its helper names describe optional roles, including planned Step 9 specialists.

In full mode, safe conflict resolution is automatic by default after notification. Choose approval-required mode per request, repository or globally. Feedback corrections always need approval. Posting a reply and resolving a thread each need their own permission. Ask to save significant decisions in an existing note, or disable notes.

See the [instructions](SKILL.md), [operating rules](references.md), [Favorites walkthrough](examples/favorites.md) and [behavioral scenarios](tests/scenarios.md).

## Scope decisions

Large additions require a scope decision. The optional create-stacked-pr helper coordinates a separately approved dependent draft while the original review continues.

The optional resolve-pr-conflicts helper prepares an isolated rebase by default. Published history replacement needs separate explicit permission and a pinned lease. A collaborator’s push stops delivery.
