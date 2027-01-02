# Review existing feedback privately

Fetch inline discussions, review decisions and general comments separately. Retain the request ID, thread ID, author type, side, original path, line range and commit where available. Retrieve later replies and resolution status with a thread-aware interface. A flat comment list does not establish unresolved counts. Report unavailable pages or resolution as unknown.

Read the cited code at its original revision where possible. Map the claim to the current path and symbol, follow the caller and compare the expected behavior with the current head. Recheck renamed files and moved lines. A new line number alone does not invalidate a finding.

| Technical status | Evidence |
| --- | --- |
| Confirmed | The same triggering condition and defect remain at the head. |
| Corrected | The reviewed head addresses the cause. State any missing regression evidence. |
| Local only | The fix exists only in a local commit or working change. The remote finding is still open technically. |
| Outdated | The cited condition no longer applies to the change. |
| Superseded | A replacement design changes the original question. Review its equivalent behavior. |
| Unverified | Context, revision or proof is insufficient. |

Report remote validity, local remediation and host resolution independently. For example, a confirmed remote defect can have a local-only candidate fix and a resolved thread. State whether the candidate has actually been tested. A resolved thread may describe a regression. A still-open thread may already be fixed. A formal decision is distinct from a bot summary. Report blockers only when supported by project rules or the observed behavior.

Group human and automated comments about the same underlying cause, retaining all source IDs. Separate different causes at the same line. Never post, react, resolve, mark outdated or contact a reviewer. Route communication to Step 9.
