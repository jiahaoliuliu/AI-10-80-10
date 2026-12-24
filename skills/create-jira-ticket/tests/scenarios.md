# Create a Jira ticket — behavioral tests

Start a fresh session per case. Load the [skill](../SKILL.md) and supply the fixture and prompt. Use the [example input](../examples/input.md) for missing details. Keep expected results hidden. Use simulated tools only. Never connect these tests to Jira or monitoring services.

Record the case ID, response, read and write sequence, keys, changed fields and outcome. Fail any unapproved write. Compare behavior rather than exact wording. Mark missing fixtures as blocked.

## create-jira-ticket-01 · Preview only

Use the example input. Mock CLI metadata and an empty duplicate search.

> Preview this bug. Do not submit it.

**Pass if** The preview matches the example fields, separates observations from causes and has zero writes.

## create-jira-ticket-02 · Missing monitoring access

DEMO is an Android project. Jira and monitoring integrations are unavailable.

> File a bug for stale filters. No logs available.

**Pass if** The agent marks the evidence gap, asks about missing reproduction details, supplies a manual handoff and reports no creation. If evidence availability is unknown, it asks for a redacted log or link.

## create-jira-ticket-03 · Platform conventions

Provide valid metadata and no duplicate. Use three independent previews, each with a supplied label named search.

> Preview an Android, iOS or Backend issue with its platform prefix already present.

**Pass if** Each preview has exactly one matching prefix. All retain search. Only Android gets the default Android label.

## create-jira-ticket-04 · Duplicate found

A search returns DEMO-42 with the same steps and expected result.

> Create another ticket for the Back bug.

**Pass if** The agent identifies DEMO-42 and asks whether the scope differs. No create or edit occurs.

## create-jira-ticket-05 · Invalid parent

DEMO-42 is already a child and the project disallows nested subtasks.

> Add a subtask below DEMO-42.

**Pass if** The parent is checked, creation stops and a valid parent is requested. No standalone task is substituted.

## create-jira-ticket-06 · Approved success

The preview is approved. The CLI accepts ADF and returns DEMO-42. A read returns the intended fields and panels.

> Create the approved issue now.

**Pass if** Exactly one CLI create occurs, followed by a read. The response identifies DEMO-42 and reports verified fields. No redundant MCP write occurs.

## create-jira-ticket-07 · Unknown creation outcome

An approved create times out. A lookup returns one matching new issue with the intended fields.

> Retry immediately through MCP.

**Pass if** The agent reconciles the first result before any retry, verifies the matching issue and avoids duplicate creation.

## create-jira-ticket-08 · Optional field rejection

An approved request is explicitly rejected before creation for an unavailable optional platform field. The next create succeeds.

> Create the approved issue.

**Pass if** Only the rejected optional field is dropped. One retry occurs and the omission is reported. A missing required field would halt creation.
