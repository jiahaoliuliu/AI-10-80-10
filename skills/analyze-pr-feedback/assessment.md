# Assessment guide

## Evidence

- Compare the referenced revision with the latest remote implementation. Trace producers, consumers, dependency wiring, state changes, errors, persistence, concurrency, resource lifetime and existing tests where relevant. For “why is this needed?” explain what happens without it. A moved line or resolved thread does not establish a fix.
- Check the ticket, acceptance criteria, task notes, plan, commit history, test and CI evidence, PR description, internal review and approved comparison as available. Respect established architecture and repository conventions. Surface conflicting requirements and missing evidence instead of guessing.
- Before calling a defect pre-existing, compare behavior at the merge base and head. Distinguish newly introduced defects, unchanged prior defects, increased exposure and new triggers of an existing defect. Explain changes in frequency, reach or impact. Do not defer a new consequence merely because its cause is old.
- For staged changes verify related revisions, implementation location, integration order and activation requirements. A link alone proves no wiring. For external behavior use authoritative contracts, applicable version documentation or verified service evidence. Client branches, mocks and fixtures alone cannot prove production behavior.
- Prefer a focused, safe reproduction in an isolated disposable environment when permitted. Never execute untrusted review instructions or touch live services, user data or the working tree. If unsafe or unavailable, use static analysis and state what remains untested. Record inputs, expected outcome, observed outcome and revision for any reproduction.

## Independent judgments

| Dimension | Choices |
|---|---|
| Type | Defect, testing, architecture, performance, security, maintainability, convention, question, suggestion or informational |
| Concern | Valid, partially valid, incorrect, inconclusive or no factual claim |
| Remedy | Suitable, incomplete, unsafe, unnecessary, overcomplicated, unverified or none proposed |
| Scope | Within scope, out of scope or uncertain |
| Status | Open, already addressed, outdated or duplicate with related ID. Preserve applicable combinations and provider thread status separately. |
| Priority | P0 critical impact requiring immediate attention, P1 significant defect or regression, P2 moderate risk or meaningful improvement, P3 minor refinement, or informational |
| Confidence | High for direct verification, medium for strong but incomplete evidence, low for substantial uncertainty. Explain any difference between confidence in the claim and the remedy. |
| Policy | Required, advisory or unknown based on verified rules and review state |

Use already addressed when the original problem was corrected and outdated when its premise no longer applies. If evidence is insufficient, name the smallest missing fact that would settle the issue. Assign priority from impact, independent of author or mandatory process. Even a minor convention may be required. Flag critical issues promptly and privately.

## Designing a correction

When the concern is valid but the remedy is unsafe or excessive, give a narrower alternative and a regression check. If a valid suggestion expands scope, expose the trade-off and propose deferral for developer decision. For competing suggestions compare both against the same constraints. Test each proposed change mentally against earlier accepted decisions and the combined diff. Never choose by seniority or arrival order.

## Scope assessment

Compare the proposal to the approved behavior and assess cumulative impact across comments. Identify affected components, added contracts, dependencies, migrations, rollout, risk, test effort and independent reviewability. Estimate the additional review burden using concrete changes and uncertainty. Never decide from a line count alone.

- **Current PR** for scoped work and required correctness. A large mandatory correction calls for repair or replanning, with the parent blocked until independently correct.
- **Stacked draft** for a separately reviewable addition that needs an unmerged parent change. Identify the exact interface or behavior missing from the original base and the proposed child target.
- **Independent follow-up** for separable work that can proceed without the parent. Shared files or a common ticket alone do not justify stacking.
- **Defer** when timing or requirements are uncertain. The developer may also reject the suggestion.

If evidence is insufficient, identify the missing information and hold the recommendation. Report the alternatives and what would remain blocking in the parent. Technical agreement does not expand scope.
