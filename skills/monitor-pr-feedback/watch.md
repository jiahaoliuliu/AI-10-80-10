# Watch policy

Start with an immediate baseline. Use one private watch for the same developer, request and compatible scope. Reuse an existing compatible watch and coordinate CI reads with the parent. Respect narrower permissions and earlier deadlines. Do not change another session or silently extend it. If scheduling or private delivery cannot be verified, return a snapshot and say monitoring is inactive.

## Timing

Use a seven-day maximum by default (168 elapsed hours from initial start). Honor explicit duration and interval overrides and any shorter runtime limit. Record the start and absolute deadline with time zone. Never auto-renew. Prefer existing authorized provider events and periodically reconcile even if no event arrives. Re-read authoritative state immediately on a new commit or relevant event, including outside working hours. Coalesce duplicate deliveries. Polling alone can only detect changes at the next successful read.

For routine checks use the first matching rule below. Recalculate after each read and at work schedule boundaries.

1. Outside configured developer working hours, check every 60 minutes. Use the configured time zone and calendar. Without a known schedule, skip this rule.
2. During pending or running CI/CD, active discussion or immediately after detecting a new commit, check every 5 minutes. Treat new discussion or a new revision as active through the next check. Continue at this pace while activity continues.
3. When waiting for reviewers or developer decisions, or otherwise idle, check every 30 minutes. Keep observing independent events during blocked work.

Respect provider backoff and rate limits. Report delayed coverage. Never schedule a read beyond the deadline. At expiry stop even during backoff. An event, restart or decision does not reset the clock.

## Recovery

Keep a sanitized private checkpoint in authorized session storage, never in the repository. Track identity, comparison, watch handle, timing, event cursor, IDs, fingerprints, thread states, review requirements, decisions, checks, conflicts and delivered notifications. Do not persist secrets or raw discussion. Advance the complete baseline only after a consistent read. Track alerts already delivered during partial reads separately. On resume verify identity, permissions and remaining time, reconcile missed events and suppress duplicates.

Stop on cancellation, deadline, closure, external merge, return to draft, loss of essential access or confirmed readiness from structured-review-feedback for the current comparison. Stop only the watch you own, report the reason and summarize unfinished work. Never start Step 10.
