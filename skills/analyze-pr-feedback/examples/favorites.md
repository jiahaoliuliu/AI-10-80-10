# Favorites and out-of-order saves

**Input** — Analyze these three pasted comments. The approved plan says the latest tap wins. In the supplied revision B, Favorites.save ignores stale completions before restoring the previous value on failure. The supplied test list covers one rejected save only.

- C1 · Bot · “Remove the redundant revision check.”
- C2 · Lee · “We never test reversed responses. Serialize all saves.”
- C3 · Pat · “Can we cover a late failure after a successful second tap?”

**Private assessment** — Three comments, one proposed test, no production change recommended. Static analysis of the supplied excerpt only. Remote status, policy and the rest of the test suite are unknown.

| ID | Assessment | Evidence and decision |
|---|---|---|
| C1 | Defect claim incorrect, removal unsafe. In scope, open, P1 risk if applied, medium confidence. | Without the guard, an old rejection could undo a later successful tap. Keep the guard and explain why. |
| C2 | Testing concern valid for the supplied tests, wider coverage inconclusive. Serialization unnecessary for this gap. In scope, open, P2, medium confidence. | Check for equivalent coverage first. Serializing saves changes response timing and could delay later taps. Approve test T1 if coverage is absent. |
| C3 | Testing question, no factual claim. Suitable test suggestion, in scope, overlaps C2, P2, medium confidence. | Link to T1. Keep the separate comment ID. |

**T1** — Start with Favorites off. Tap on, off, then on again. Complete the second and third saves successfully, then reject the first. Assert that Favorites stays on. With only two taps, restoring the initial off value could accidentally match the latest choice. Verify in isolation that removing the guard would fail this check. No test has been run.

**Developer** — Approve T1 for C2 and C3. Explain C1.

**Handoff** — T1 only, contingent on missing coverage. Preserve the guard. Prepare a private explanation for C1. No public reply or resolution authorized.

## Additional sync request

C7 adds sync against a store available only on the parent. Recommend a dependent draft for sync and keep the required rollback fix in the parent. If the store is already available on the base, consider an independent follow-up.
