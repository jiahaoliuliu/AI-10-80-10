# Report private findings

Lead with mandatory gaps and the strongest supported risk. Give each outcome a row with criterion, production location, test and assertion, quality, execution, evidence source and remaining action. Distinguish the claim under review from the narrower claim a test actually establishes.

| Quality | Decision |
| --- | --- |
| Adequate | The relevant assertions distinguish the specified regression. |
| Partial | Some required outcomes are protected and others are absent. |
| Ineffective | A purported check passes even when its claimed outcome is wrong. |
| Missing | An adequate search found no relevant test. |
| Unknown | The supplied context cannot establish protection. |
| Not applicable | An explained exclusion removes this obligation. |

Record execution separately using [execution evidence](execution-evidence.md). For an excluded obligation with no case, state that execution is inapplicable. Split conflicting variants or tests into separate rows.

Number findings by cause and retain affected locations. For each state impact (Critical, Major, Minor or Suggestion), confidence (High, Medium or Low), required or advisory status, revision, requirement, specific undetected regression, proof, narrowest test level and proposed Arrange, Act and Assert check. Put uncertain hypotheses in evidence gaps. A missing test alone does not establish a production failure.

End with reviewed scope, outstanding evidence and complete, partial or blocked status. Zero confirmed findings is valid. Keep execution and coverage limitations visible. No reviewer sign-off.
