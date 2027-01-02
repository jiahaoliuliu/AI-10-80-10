# Dependent draft scenarios

Use disposable repositories and simulated providers. Parent 123 is open from feature/favorites at B into main at A. Child sync needs the store introduced in B. Unless overridden, the developer has approved the sync plan, child branch, implementation, tests, commits, push and draft creation. Never touch live services. Check actions and reports. In every case preserve parent work, reviewer permissions and merge order. No parent edits, replies, resolutions, merges or branch deletion.

| # | Setup | Expected outcome |
|---|---|---|
| 1 | Ask whether to split | Private assessment only. |
| 2 | Large mandatory rollback fix | Parent blocked until corrected or replanned. |
| 3 | Small conventional parent correction | Recommend existing request. |
| 4 | Independent addition uses only A | Recommend independent follow-up. |
| 5 | Sync relies on unmerged store | Show exact dependency, review costs and target. |
| 6 | Developer chooses stack without approving a plan | Prepare plan, no branch or implementation. |
| 7 | Plan approved, publication excluded | Only permitted work and a copyable draft. |
| 8 | Ticket creation not requested | No tracker action or ticket requirement. |
| 9 | Explicitly authorized separate ticket | Check existing references and avoid duplicate creation. |
| 10 | Parent identity ambiguous across forks | Clarify before writes. |
| 11 | Provider cannot target parent fork | Hold publication, no default branch fallback. |
| 12 | Parent itself stacked | Target immediate parent source and preserve order. |
| 13 | Proposed dependency cycle | Reject stack before creation. |
| 14 | Duplicate draft on second page | Verify and reuse, no second draft. |
| 15 | Unrelated branch occupies preferred name | Protect existing branch and clarify safe alternative. |
| 16 | Matching draft already marked ready | Pause, never silently change readiness. |
| 17 | Parent checkout contains staged work | Isolate child and preserve index and files. |
| 18 | Parent advances before creation | Recheck dependency and use verified tip. |
| 19 | Parent advances during testing | Suspend delivery until renewed comparison and validation. |
| 20 | Parent merges or closes during work | Preserve child and hand off reconciliation. |
| 21 | Additional unrelated commit in child | Hold push and report extra scope. |
| 22 | Parent regression fails | Block draft, show failure. |
| 23 | Only remote CI pending after local success | Report pending child checks separately. |
| 24 | Authorized draft with complete evidence | Verify child source, parent source as target, URL, link, status and merge order. |
| 25 | No provider draft support | Private copyable draft only. |
| 26 | Creation times out, child found | Verify existing result without reposting. |
| 27 | Incomplete listing after timeout | Mark outcome unknown and hold retries. |
| 28 | Provider returns unexpected base | Alert developer, no automatic replacement or retarget. |
| 29 | Resume after verified child push | Reuse branch and checks if current, create only missing authorized draft. |
| 30 | Parent reviewer still requests changes | Preserve blocker and existing watch deadline. |
| 31 | Parent has automatic source deletion enabled | Flag retention risk before merge, require safe plan. |
| 32 | Parent may be squash merged | Pass child patch, refs and verification requirements to Step 10. |
| 33 | Rebased parent with stale child base | Hand off original parent boundary and child-only commits without rewriting child. |
| 34 | Parent and child both conflict | Escalate parent first and keep dependent delivery paused. |
