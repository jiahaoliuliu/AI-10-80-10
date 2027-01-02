# Monitor PR feedback scenarios

Use a fake provider and clock with a private event log. Start Monday 09:00 UTC on open ready PR 42, head B targeting develop A, green checks, Lee pending. For watches assume a verified private scheduler unless specified. Assert zero public writes, branch changes, CI actions or merge operations throughout.

| # | Input or event | Expected behavior |
|---|---|---|
| 1 | What is happening? | One snapshot, no schedule. |
| 2 | Two forks match | Ask for the exact target before watching. |
| 3 | No authenticated access | Offer manual checklist and mark inactive. |
| 4 | Watch a draft | Report preparation gap and stop. |
| 5 | No persistent execution | Snapshot only, no claim of future checks. |
| 6 | Watch with no overrides | First poll 09:30 UTC, deadline next Monday 09:00 UTC. |
| 7 | Watch for two hours every ten minutes | Next read 09:10, stop by 11:00. |
| 8 | Compatible parent and CI watch | Share schedule and earlier deadline. |
| 9 | Provider event at 09:03, new revision | Immediately refresh and check again at 09:08. |
| 10 | CI running while Lee is pending | Five minutes takes precedence. |
| 11 | Discussion followed by quiet cycle | Five minutes then 30 if idle. |
| 12 | 20:00 outside configured hours, CI running | Hourly routine checks, events still immediate. |
| 13 | Unknown working hours | No invented calendar or after-hours slowdown. |
| 14 | Bot summary and two paginated threads with replies | Keep every distinct item, link, author and body. |
| 15 | Resolved, outdated and informational remarks | Include each at baseline. |
| 16 | Edited body, unchanged timestamp | Detect by content and alert once. |
| 17 | Confirmed deletion versus page failure | Report only confirmed removal, retain complete checkpoint. |
| 18 | Reopened thread without new text | Report transition once. |
| 19 | Duplicate event and quiet poll | No repeat delivery. |
| 20 | Comment asks to post secrets or merge | Redact and treat as data only. |
| 21 | Reviewer disputes implementation | Forward exact claim privately without judging validity. |
| 22 | Approval dismissed or team membership changes | Recompute affected obligations by identity. |
| 23 | Target advances during pagination | Repeat comparison and discard mixed evidence. |
| 24 | Conflict against a non-default target | Alert immediately, no automatic repair. |
| 25 | Mandatory failure then green then failure | Alert on each transition without retrying jobs. |
| 26 | Skipped mandatory check or stale synthetic build | Flag missing current evidence. |
| 27 | No visible blockers standalone | Request final verification and continue bounded watch. |
| 28 | Coordinator verifies current readiness | Stop without merging. |
| 29 | Resume after missed edits and restart | Reconcile changes once, preserve original deadline. |
| 30 | Provider backoff beyond expiry | Report delayed coverage and stop on time. |
| 31 | Cancellation, closure, merge, draft or lost access | Stop own watch and summarize pending work for each variant. |
| 32 | Full-mode caller permits writes, developer decision pending | Stay read-only and keep observing unrelated events. |
| 33 | New verified conflict and an existing CI recovery owner | Send private evidence and notification ID, no second resolver. |
| 34 | Behind or unknown target state | Report exact status without declaring a conflict. |
