# Favorites review

Simulated private preview for [request 123](https://example.org/project/pulls/123). Posting account is the request author. Each literal block is the complete proposed public body for its named inline thread.

## 1. R1 v1 — Correction

[Lee · C1 · Favorites.save line 42](https://example.org/project/pulls/123#C1) — “Can a failed request undo a later tap?”

Private evidence — The current pushed revision guards stale responses. The regression test passes locally. Remote CI is pending.

```text
I’ve updated the rollback logic so an older failure can’t undo a newer selection. The regression test passes locally, and CI is still running.
```

## 2. R2 v1 — Disagreement

[Pat · C3 · Favorites.save line 39](https://example.org/project/pulls/123#C3) — “Can we remove the revision check?”

Private evidence — Three taps ending in a selected item reproduce the stale rollback without the guard.

```text
I’d keep the revision check. If the first save fails after two later saves succeed, restoring the original value would undo the user’s latest selection.
```

## 3. R3 v1 — Proposed split

[Lee · C7 · Favorites.store line 18](https://example.org/project/pulls/123#C7) — “Can we sync favorites across devices?”

Private evidence — The parent introduces the local store. No child has been published.

```text
This PR covers local persistence. I’d suggest a separate draft based on this branch so we can review offline retries and cross-device conflicts together.
```

## 4. R3 v2 — Verified child draft

Same account and [C7 on the parent](https://example.org/project/pulls/123#C7). This later snapshot supersedes the unpublished v1. The developer approved the split. Draft 124 targets the source branch of 123, includes the sync changes and is visible to the reviewer.

```text
I’ve opened [draft PR 124](https://example.org/project/pulls/124) for cross-device sync. It builds on the local store in this PR, so we can review retries and conflict handling separately. This PR needs to merge first.
```

## Batch decision

“Publish R1 v1 and R3 v2. Shorten R2. Skip the coverage bot.”

Recheck both destinations and publish only those two approved versions if still accurate. Return their verified links. Keep C7 open. If draft 124 has been closed, hold R3 and reassess without delaying an independent R1.

**R2 v2** — Same account and [C3](https://example.org/project/pulls/123#C3), still awaiting approval.

```text
I’d keep the check because a late failure could undo the latest selection.
```
