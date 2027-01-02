# Favorites review

**Request** — Rebase Favorites request 42 locally and resolve compatible imports. Do not push.

**Private notice** — Source feature/favorites at B conflicts with develop at C in the screen imports. The source adds a Favorites store and the target adds telemetry. Both symbols are used. Low risk. I’ll preserve both in an isolated candidate and check the screen and its tests.

**Illustrative result** — B replayed as D. Both imports are used and sorted. Build, save tests and telemetry checks pass on the candidate. A new target E adds unrelated documentation. The combined check is clean and policy allows a behind branch. No restart. D is based on C and remains local. Remote request 42 still points at B.

**Different incident** — One branch rolls back a failed save and the other keeps the selection for offline retries. Hold the conflicting region. Ask whether transient failures should retain the pending selection and which permanent errors require rollback. Test both outcomes and out-of-order saves after the decision.

**Dependent draft** — Sync request 43 targets feature/favorites. Record B before any authorized publication of D. Reassess 43 against D and identify the sync-only series using B. Preserve its draft status and report any required reconciliation without pushing to 43.
