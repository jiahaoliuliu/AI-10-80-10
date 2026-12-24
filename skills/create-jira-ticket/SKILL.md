---
name: create-jira-ticket
description: "Turn agreed requirements into a Jira task, story, bug or subtask. Use for new issues, parent validation, Android, iOS and Backend ticket conventions, bug evidence collection and structured Jira descriptions. Can prepare copyable fields offline."
---

# Create a Jira ticket

Start with the problem, who experiences it and what observable result would resolve it. Use the supplied brief, examples and acceptance decisions. Ask only for missing information that changes the ticket or its destination.

## Select the destination

1. Check the project's documented ticket conventions and any explicit overrides. Prefer an authenticated Jira CLI for each Jira operation. If the CLI is unavailable or lacks the required capability, try Jira MCP, then an authenticated Jira API. Confirm the same site and project when switching tools. Never repeat a write through another tool until its outcome is known. Use the manual handoff below if no authorized route exists. Never ask for secrets in chat.
2. Resolve the site and project from a supplied issue link, project configuration or accessible sites. Ask when multiple destinations match. Check the available issue types, required fields and allowed values for that project and type.
3. For a subtask, fetch the parent first. Confirm the parent belongs to the intended project and accepts the selected child type. Use the project's subtask type and parent reference. Exclude fields restricted to other types.
4. Search the target project for the same behavior and affected area. For subtasks, inspect existing children too. If a likely duplicate exists, show its key and explain the overlap. Ask whether to refine it or proceed with distinct scope. If search is unavailable, disclose that before creation.

## Gather evidence for bugs

1. Identify the affected platform, environment, build or service version and incident time window with time zone. Use existing evidence before requesting more details.
2. Check which monitoring MCP connections the investigation requires. Jira access alone may be insufficient. For example, inspect a mobile crash in Firebase Crashlytics and correlate it with service logs or traces in Datadog. Use other relevant providers when appropriate. Query only authorized sources within the incident scope.
3. If a required MCP is missing, inaccessible or lacks the relevant evidence, ask the user for a redacted log or stack trace, or a link to the relevant crash report, logs or trace. Ask only for missing evidence. If a link cannot be opened, label it as unverified and request an excerpt if needed.
4. Summarize observed errors, timing and impact. Keep suspected causes separate from verified findings. Include only sanitized excerpts and links approved for the ticket audience. If evidence is unavailable, state what is missing in the preview and let the user decide whether to file with that gap.

## Prepare the fields

Write a short summary naming the action and outcome. For bugs, capture reproduction steps, expected behavior, actual behavior and known environment details. Separate confirmed facts from hypotheses.

Use the user's explicit instructions and project conventions first. Otherwise, choose the summary prefix by the platform responsible for the work.

| Platform | Default summary prefix |
| --- | --- |
| Android | `[Android]` |
| iOS | `[iOS]` |
| Backend | `[Backend]` |

Apply the prefix once. If ownership is unclear, multiple platforms are involved or an existing prefix conflicts with the target, ask which prefix to use. Preserve supplied labels and add the `Android` label by default for Android work only. Use project conventions for other labels. Set the platform only when the target exposes a compatible field and value. Resolve IDs and field shapes from current metadata. Never reuse IDs from another site.

Use the project's description template if supplied. Otherwise use these three sections in order.

| Section | Contents | ADF panel |
| --- | --- | --- |
| Context | Affected users, current behavior and impact | `note` |
| Acceptance Criteria / Definition Of Done | Bullets with observable outcomes, including relevant failure cases | `success` |
| Dev Notes (Optional) | Constraints, dependencies, investigation evidence and approved source links | `info` |

For rich text, use an Atlassian Document Format (ADF) document with version 1 and three top-level panel nodes. Start each panel with a paragraph containing a bold title. Use a bullet list for the criteria. Preserve the original source link in Dev Notes as an inline card when authorized for the ticket audience. Omit credentials and redact sensitive evidence.

## Approve and create

- Present the destination, issue type, parent if applicable, summary, description, labels, extra fields and planned uploads. Wait for explicit approval of the requirements and creation before writing to Jira. A request for a preview ends here.
- Use the selected tool's declared payload format. Prefer creating the issue with the full description. If only an edit supports ADF, include that edit in the approval preview, create once with readable text, then update the returned key's description. If rich text is unavailable, retain readable sections and disclose the limitation.
- If Jira explicitly rejects an unavailable optional field before creation, omit that field and retry once. Report the omission. Resolve missing required fields with the user. After a timeout or ambiguous result, search for the created issue before any retry. Stop if the outcome remains uncertain.
- Check file existence, audience, upload capability and approval before attaching evidence. Confirm uploaded files on the issue. If upload fails, report what remains to attach and describe the capture needed. Never recreate the issue to recover from a failed follow-up step.

## Existing issues

For ordinary edits, use `update-jira-ticket`. For an approved formatting-only request, refetch the issue, preserve its content and links, change only the description and check that unrelated fields remain intact. Stop if the source changed after review.

For conversion to a subtask, confirm the current hierarchy and target parent. Use Jira's supported Move workflow with explicit permission. If unavailable, give manual Move instructions. Never substitute a replacement issue or a combined type and parent edit. Refetch the resulting key and verify the hierarchy before further changes.

## Verify and report

Read back the issue. Check the key, type, parent, summary, labels, platform, description, source links and attachment list against the approved fields. Inspect rendered panels when available. Distinguish verified content from unverified styling. Report discrepancies and pending steps alongside the issue link. Avoid dumping connector responses.

Check status, sprint and board backlog visibility independently when relevant. Only claim backlog placement after checking the requested board.

## Manual handoff

When no write integration is available, return copyable fields in the same section order, list unverified metadata and explain how to select the project, issue type and parent in Jira. Ask the user to check for duplicates before submitting. State clearly that no issue was created.
