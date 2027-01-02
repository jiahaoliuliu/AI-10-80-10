# Private review report

Lead with the greatest demonstrated impact. Group one cause with multiple symptoms under one stable number and retain all affected locations. Keep independent causes separate. Include every material finding without a fixed cap.

For each confirmed finding include the following.

- **Identity** — number, concise consequence, severity, confidence, origin and revision with file, symbol and line where available. Anchor deleted code to the old side. Never invent locations.
- **Proof** — starting state, trigger, reachable path, expected versus actual effect and user or system impact. Cite the applicable rule when relying on a convention. Distinguish static reasoning from observed execution.
- **Next action** — smallest reasonable remedy, correction risk and a proposed regression check with Arrange, Act and Assert. Explain unresolved policy choices. Do not authorize work.

## Independent judgments

| Dimension | How to decide |
| --- | --- |
| Severity | Critical for data loss, severe exposure or widespread failure. Major for material incorrect behavior or a failed mandatory outcome. Minor for bounded impact. Suggestion for optional improvement. Record mandatory rule breaches separately from severity. |
| Confidence | High for direct proof. Medium for supported reasoning with a stated secondary assumption. Low for missing decisive evidence. Put low-confidence claims and any unproven trigger in verification gaps. |
| Correction risk | Assess scope, reversibility, contracts and validation independently. Flag decisions about data, compatibility or policy even when the code change looks small. |

Compare the same trigger at the baseline and candidate. Use **regression** when working behavior broke, **introduced** for a new failing path, **exposed** for an old defect newly reachable, or **aggravated** when existing harm increased. Keep relevant unchanged **pre-existing** defects separate. Use **uncertain** when origin cannot be established. A proven current defect may have uncertain origin.

## Close or resume

Separate required corrections, advisory suggestions, pre-existing issues and verification gaps. If nothing is confirmed, say so within the declared scope. Summarize comparison, inspected paths, exclusions, evidence actually available and missing checks. Redact sensitive details. End with complete for the declared scope, partial with reason, or blocked with the minimum missing input. Completion confers no approval.

On a new revision compare prior and current behavior for each ID. Mark resolved, still present, superseded by changed requirements or design, or unverified. Separate unpublished fixes from published state. Recheck neighboring paths and dependent consumers. Reuse only conclusions whose assumptions still hold. Preserve the prior record and identify any fresh defects.
