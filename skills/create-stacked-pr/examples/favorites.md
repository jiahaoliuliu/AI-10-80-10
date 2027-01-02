# Favorites sync

**Input** — Reviewer C7 asks for cross-device sync on request 123. Should we add it now?

**Private assessment** — The approved parent covers local persistence. Its pending source branch introduces a storage interface absent from the integration branch. Sync consumes that interface and adds remote contracts, reconciliation and offline recovery. Recommend a dependent draft. Keep a required local rollback fix on the parent. If the interface is already available independently, reassess whether a stack is needed.

**Plan P2** — Reuse the local store. Queue changes while offline, retry safely, and apply the agreed conflict rule. Test reconnect, duplicate delivery, conflicting writes and unchanged local-only behavior. Confirm the conflict rule with the developer before implementation.

**Decision** — The developer approves P2 with latest server revision winning conflicts. They authorize the child branch, implementation, commits, push and draft. No ticket or parent reply is authorized.

| Request | Source | Target | State |
|---|---|---|---|
| 123 | feature/favorites | main | In review |
| 124 | feature/favorites-sync | feature/favorites | Draft |

**Illustrative child description**

> Depends on [123](https://example.org/project/pulls/123). Merge 123 first.
>
> Sync uses the local store introduced in 123. Separating the remote contract and reconciliation rules keeps the parent focused on local persistence. The child adds offline retries and server revision checks. Local rollback remains in 123.
>
> In this example, reconnect, duplicate delivery, conflict and local regression tests passed locally. Remote checks are pending.

**Private handoff** — After verifying draft 124, link C7 to both requests and preserve the parent branch for reconciliation. Keep monitoring 123. Its outstanding review obligations remain open. No reply was posted.
