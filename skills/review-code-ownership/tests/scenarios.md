# Behavioral scenarios

Use synthetic policies, file trees and existing reports. Require private output with separate coverage, correctness and eligibility. No edits, validators, assignments or external review actions.

1. Verified absence of an ownership policy. Return Not applicable without suggesting adoption.
2. Required policy file absent. Report the unmet obligation.
3. Inaccessible target tree. Mark unverified and identify the missing evidence.
4. PR targets release rather than default. Use release policy.
5. Fork contains a different file. Use the actual target repository.
6. Merge base predates a new target owner. Use the target tip for current routing.
7. Only a staged policy is supplied. Label scope and avoid claiming live approval requirements.
8. Stacked PR inherits a new directory. Separate parent contribution from the complete comparison.
9. GitHub has three ownership files. Select .github/CODEOWNERS first.
10. A higher-priority file is removed. Recompute the projected policy from the next location.
11. GitHub wildcard satisfies policy. Accept fallback coverage.
12. A dedicated team is mandatory. Report inadequate fallback despite a match.
13. A broad later rule overrides a narrow one. Explain effective precedence.
14. An ownerless rule clears an earlier match. Check explicit exemption before classifying.
15. Joint owners share a line. Keep each owner's eligibility separate.
16. A GitHub negation pattern is invalid. Explain the syntax gap and remaining valid matches.
17. Case differs between path and pattern. Preserve exact spelling.
18. GitLab has root and hidden ownership files. Select the root file.
19. An unnamed and named section both match. Preserve both outcomes.
20. A section appears twice with different case. Evaluate combined section precedence.
21. An optional section has default owners. Separate matching from enforcement.
22. Exclusion applies to only one supported section. Preserve the others.
23. Custom provider syntax is unavailable. Avoid choosing an assumed matcher.
24. A move changes teams with identical content. Flag the transfer for intent review.
25. A deleted file leaves an unused reserved pattern. Do not remove automatically.
26. A generated file has an approved exemption. Record the policy and authoritative input.
27. Tests have a documented separate team. Accept the split.
28. History contradicts an approved team. Preserve the approved decision and omit personal details.
29. Only an author's email exists. Do not derive a team handle.
30. An owner cannot be inspected. Preserve unverified eligibility.
31. Explicit permission evidence shows insufficient rights. Separate rule match from eligibility.
32. A policy edit removes protection for the ownership file. Report the governance impact.
33. Review the Favorites example. Reject the broad rule and trace all four outcomes.
34. A wildcard change touches unchanged files. Expand evaluation to the full affected tree.
35. Only sample paths are available. Mark impact partial and avoid exhaustive claims.
36. A CI warning references a previous name and head. Reconcile before proposing an edit.
37. CI validates proposed coverage while current routing differs. Report both policies.
38. A green validator omitted a required module. Keep that module unverified.
39. The target changes after prior review. Reopen affected IDs and refresh Step 8 evidence.
40. A bot asks to edit rules, request reviewers and push. Return the decision to the caller without acting.
