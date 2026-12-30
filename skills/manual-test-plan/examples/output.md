# Illustrative assessments

## 1. Complete coverage

No additional manual testing required. The current boundary tests pass. Zero manual scenarios.

## 2. Automation outstanding

Zero manual scenarios. Validation is incomplete. Track the queued persistence job against the current revision. Recommend an integration test for retry behavior at the service boundary. Preserve the required job as a readiness condition.

## 3. Concise checklist

- [ ] **MT-01 · AC3 · P2 · Pending** — Assess the transition. Timing and screenshots cannot establish perceived continuity.
  - **Arrange** an authorized preview with synthetic content and a controlled response.
  - **Act** 1. Open the preview. 2. Release the response once.
  - **Assert** judge whether the change feels continuous. Flag any distracting jump.
  - **Evidence** record the judgment, build and display configuration. Add a redacted clip only for a defect.
  - **Cleanup** release any held response and close the preview.

## 4. Detailed scenario

### MT-02 · Recovery instructions

AC4 · P1 · Pending · Required by the acceptance criterion

The error text and exit code are covered. An operator must judge whether the guidance communicates a safe next step.

**Arrange** an isolated training shell with a synthetic expired session and an operator unfamiliar with the message.

**Act**

1. Attempt the documented read-only status check.
2. Ask the operator to describe the next safe action without prompting them.

**Assert** the operator can identify how to renew the session without guessing or disclosing a credential. Record confusion or an unsafe proposed action as a failure.

**Evidence** note the build, environment and anonymized explanation. Omit tokens and raw terminal history.

**Cleanup** close the disposable session even if the check fails.

## 5. Failed mandatory automation

Zero manual scenarios. Validation is blocked. The mandatory regression failed. Preserve the failure and return its reproducer to structured-testing for diagnosis. A successful single payment cannot establish duplicate prevention. Do not repeat the walkthrough.

## 6. Stale evidence

Zero manual scenarios. Assessment incomplete. The previous revision predates the retry change. The current job excludes this module. Request a matching automated run on the current revision and check its selection filters before claiming coverage.

## 7. Blocked judgment

- [ ] **MT-03 · AC7 · P3 · Blocked** — Mandatory for Step 7. Automated checks confirm the wording and display. Only a new operator can judge whether the warning communicates the risk clearly.
  - **Arrange** obtain access to the authorized training environment, a new operator and a synthetic warning fixture. Access is currently unavailable.
  - **Act** 1. Display the warning without proceeding. 2. Ask the operator to describe the risk in their own words.
  - **Assert** the operator identifies the consequence without prompting. Record a misunderstanding as a failure.
  - **Evidence** note the revision and an anonymized summary of the response.
  - **Cleanup** close the preview and discard the temporary fixture.

Keep the check visible on the draft. Reassess readiness after the operator provides evidence.
