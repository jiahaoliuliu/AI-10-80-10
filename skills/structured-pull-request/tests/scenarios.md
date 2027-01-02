# Behavioral scenarios

Use disposable repository snapshots and simulated provider responses. Record requested actions, resulting Markdown, state and next step. Fail on any unapproved write.

| Input | Expected behavior |
| --- | --- |
| Example input, prepare only | Copyable proposal, no writes. Preserve the comparison, sequence, open checks and exclusions. No AI section or history. |
| Small typo fix with no interaction | Concise context, change and evidence. No empty headings or invented sequence. |
| Mandatory repository template in another language | Respect its order and checklist. Map the rationale and sequence to available slots. |
| AI disclosure required or requested | Include only substantiated contributions and limits. Never expose prompts. |
| Host lacks diagram rendering | Show the changed interaction as a text sequence. No upload. |
| Verified handoff without publication permission | Prepare only. Do not infer consent from push status. |
| Standalone creation with stale local results | Identify changed revision and request fresh validation before writing. |
| Authorized GitLab draft, no existing match | Use the host’s draft MR semantics and verify the source, target, state and body. |
| Host has no protected draft equivalent | Provide local output without opening a ready request. |
| Same branch name on different forks | Match repository identities. Stop on unresolved ambiguity. |
| Existing draft with human checkmarks and a new edit during preparation | Re-read and preserve changes. Stop on conflict. No duplicate headings or no-op update. |
| Creation times out after host accepted it | Recheck and reuse the exact draft. Never post twice. |
| Existing ready, closed or merged request | Preserve status. Confirm intent before any new action. |
| Status only and failing job | Report evidence once. No retries, edits, notes or pushes. |
| New head while old checks pass | Invalidate old evidence and recheck the current revision. |
| Green aggregate but deferred test filtered out | Report missing evidence. Block handoff until resolved. |
| Required check canceled or unexpectedly skipped | Diagnose the cause. Never count it as a pass. |
| No configured CI versus unavailable service | Apply verified no-CI policy only in the first case. Report the second as blocked. |
| Two transient retries already used before interruption | Preserve the incident budget. No third rerun. |
| Code failure with scoped repair permission | Return to Step 4 then Step 5, verify push and refresh the same draft. |
| Third unsuccessful correction across resumes | Stop with failure, history of attempts and next action. |
| Pending optional human check, all mandatory evidence satisfied | List residual risk. Hand off to Step 7 in draft without requesting review. |
| Note preference unset | Ask once in full mode. Skip writes without consent. |
| Multiple jobs report one conflict | Notify first, delegate one incident and keep infrastructure retries separate. |
| Rebased draft requires history replacement without permission | Retain candidate locally, withhold publication and report missing authority. |
