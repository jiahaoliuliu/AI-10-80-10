# Structured review

Use Step 7 for a private review of the entire change before involving external reviewers. Provide the task, approved plan and Step 6 handoff, or start with a local diff and expect a partial report.

- “Review this PR” inspects without editing. “Verify the previous corrections” rechecks the findings.
- “Run full Step 7” defaults to balanced corrections. Select conservative to approve fixes individually or extended for specific pre-authorized work. Specify limits such as “no push” or “no notes”.
- Optionally use review-pr-locally to separate the published change from unpublished edits and check existing comments privately.
- Use [review-code-changes](../review-code-changes/README.md) for private technical findings and suggested regression checks when available.
- Use review-test-coverage for test effectiveness and android-test-coverage-review for affected Android cases. A passing run and adequate regression protection are separate judgments.
- Use review-ui-changes and optionally android-ui-review to compare affected interfaces with approved designs and current runtime evidence. Missing media and confirmed UI defects are separate findings.
- Use review-code-ownership to compare current routing with projected assignments and check unintended transfers. Ownership changes require a developer decision.
- Review the evidence yourself. Sign-off applies only to the reviewed revision. Step 8 handles requesting review.

[Instructions](SKILL.md) · [Android companion](../android-code-review/README.md) · [Flow chart](../../docs/diagrams/step-7.png) · [Mermaid](../../docs/diagrams/step-7.mmd) · [Example input](examples/input.md) · [Example result](examples/output.md) · [Scenarios](tests/scenarios.md)
