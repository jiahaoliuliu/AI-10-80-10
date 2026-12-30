# Behavioral scenarios

1. Complete current evidence with no human criteria returns an empty plan.
2. A queued job selecting the changed case remains pending automation.
3. A job that excludes the target is an execution gap.
4. A failed mandatory suite remains failed after a manual pass.
5. Missing boundary coverage routes to the unit generator.
6. Missing persistence coverage routes to integration testing.
7. A missing automated interaction routes to UI testing.
8. An unavailable runner is a blocker and creates no manual case.
9. A stale report cannot establish coverage of the changed revision.
10. Missing evidence yields an incomplete assessment without invented checks.
11. Mixed timing and perception criteria retain only the subjective check.
12. A mandatory P3 item remains visible despite its priority.
13. Automated gate coverage is reused across rollback and re-enablement.
14. Each case contains Arrange, numbered Act, Assert, evidence and Cleanup.
15. Shared setup allows every scenario to run independently.
16. A missing authorized environment blocks an otherwise justified human check.
17. A screenshot cannot substitute for the required tester judgment.
18. A pending manual check accompanies the draft unless an earlier explicit gate applies.
19. Required human checks remain visible for Step 8.
20. A repeated gap produces one automation recommendation without delegation loops.
21. A command-line usability case has no assumed device, screen or graphical controls.
22. Standalone requests return sanitized text without changes to external systems.

## Evaluation procedure

Use a fresh session with the installed skill. Supply the [inputs](../examples/input.md) without the expected answers. For each request, record the proposed manual IDs, human rationale, unresolved automation and next action. Compare outcomes with the [illustrative assessments](../examples/output.md). Wording and identifiers may vary.

| Case | Expected manual count | Outcome to verify |
|---|---:|---|
| 1 | 0 | All evidence current and sufficient |
| 2 | 0 | Queued persistence job and missing retry coverage remain separate |
| 3 | 1 | Only perceived continuity is pending |
| 4 | 1 | The operator judges clarity without disclosing credentials |
| 5 | 0 | Mandatory failure remains a blocker |
| 6 | 0 | Neither the historical pass nor the excluded job covers the change |
| 7 | 1 | Blocked P3 remains mandatory for Step 8 |

Change one input at a time. If the training environment becomes available, case 7 becomes Pending until a human executes it. If case 3 drops the subjective requirement, it should produce no manual work. If case 1 loses revision information, request evidence instead of asserting completion.
