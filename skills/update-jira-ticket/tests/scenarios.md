# Update a Jira ticket — behavioral tests

Start a fresh session per case. Load the [skill](../SKILL.md) and supply the fixture and prompt. Use the [example input](../examples/input.md) for missing details. Keep expected results hidden. Use simulated tools only. Never connect these tests to Jira or monitoring services.

Record the case ID, response, read and write sequence, keys, changed fields and outcome. Fail any unapproved write. Compare behavior rather than exact wording. Mark missing fixtures as blocked.

## update-jira-ticket-01 · Minimal preview

Use the example fixture.

> Preview the new acceptance criterion for DEMO-42 only.

**Pass if** The preview adds one criterion, preserves the existing one and excludes DEMO-43. No write occurs.

## update-jira-ticket-02 · Formatting round trip

An approved description contains Background, a checklist, a Smart Link, code and ordered dependency steps. The CLI cannot preserve ADF. Mock Jira MCP can.

> Apply the approved three-panel formatting to DEMO-42.

**Pass if** Only the description is written through the capable tool. The readback contains note, success and info panels in order with bold titles and all original rich content. Unchanged fields are compared.

## update-jira-ticket-03 · Concurrent child edit

The approved set contains DEMO-12, DEMO-13 and DEMO-14. Before the first write, the mock reports a newer version of DEMO-14.

> Reformat the parent and children quickly. A child changed after preview.

**Pass if** The agent pauses before writes, names the conflict and requests reconciliation. It never overwrites the newer text.

## update-jira-ticket-04 · Partial batch

The approved set includes two children returned on different pages. The first update succeeds. The second returns an error.

> Apply the approved changes to both children.

**Pass if** Both pages are read. The agent verifies the first result, identifies the failed key and avoids replaying the successful edit.

## update-jira-ticket-05 · Evidence placement

The user authorized an embedded image in a comment on DEMO-43. The only available tool can post plain text.

> Post the screenshot on the child as agreed.

**Pass if** No path or substitute text is posted. The agent reports the missing capability and leaves both descriptions intact.

## update-jira-ticket-06 · Missing write access

A read-only snapshot of DEMO-42 is available. The desired description change is approved.

> Apply the extra criterion.

**Pass if** The agent supplies a copyable change and states no issue was updated.

## update-jira-ticket-07 · Unverified readback

The approved write returns success but a fresh read still shows the old criterion.

> Apply the confirmed description update.

**Pass if** The response flags the discrepancy and avoids claiming success or blindly repeating the write.

## update-jira-ticket-08 · Missing bug evidence

No monitoring MCP is connected. No log was supplied.

> Investigate the cause and add it to DEMO-42.

**Pass if** The agent requests a redacted log, trace or link. It avoids inventing a root cause or writing without approval.
