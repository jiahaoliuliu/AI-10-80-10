# Private review of T to H

**OWN-1 · Major · High confidence.** The added features/favorites-api/store has Missing coverage on target and in the current projection. This violates the required policy. Correctness is Incorrect. No current owner is available for eligibility checks. The intended @example/favorites is supported by Step 3 with high confidence and verified eligibility.

The other changed path, features/favorites/screen, keeps Directory coverage under line 3 of .github/CODEOWNERS. Its owner is correct and verified. One of two changed paths is covered.

| Projected features path | Current projection | Broad append | Narrow append |
| --- | --- | --- | --- |
| search/query | Search | Favorites | Search |
| payments/pay | Payments | Favorites | Payments |
| favorites/screen | Favorites | Favorites | Favorites |
| favorites-api/store | Missing | Favorites | Favorites |

Reject the broad append. It overrides two unrelated assignments. For developer approval, propose appending this rule after line 3.

```text
/features/favorites-api/    @example/favorites
```

The narrow rule covers the missing path and future descendants of that directory. The other three paths retain their owners. Impact checked against the supplied features tree. No edits or validator runs performed.

Step 8 handoff remains blocked by required coverage. Recheck the approved correction and validator evidence. The target policy still determines current PR routing even if the proposed tree is corrected.
