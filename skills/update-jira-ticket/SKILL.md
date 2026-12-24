---
name: update-jira-ticket
description: "Update existing Jira issues or subtasks, reformat rich descriptions, or add approved evidence while preserving unrelated fields. Use for an existing ticket key or a specified parent and child set."
---

# Update a Jira ticket

## Identify the target

1. Resolve the Jira site and issue keys from the latest request. Verify the summary, type and parent before selecting a platform task or its parent. Ask if the target is ambiguous. A branch name alone cannot identify the destination.
2. Prefer an authenticated Jira CLI. For capabilities it lacks, use Jira MCP or an authorized Jira API on the same site. If no write route is available, provide exact manual edits and state that nothing was applied.
3. For a hierarchy request, read the parent and enumerate all children, including paginated results. List the exact keys and count in scope. Never extend a parent-only edit to its children.
4. Save the current version or update time, rich description and relevant metadata for each target. Include summary, type, parent, status, assignee, priority, estimate, labels, components, platform and links. Keep this snapshot private.

## Prepare a minimal change

Show the intended difference per key. Preserve existing prefixes and labels unless explicitly changing them. For requested platform normalization, use project conventions or the appropriate `[Android]`, `[iOS]` or `[Backend]` prefix once. Confirm ambiguous ownership. Validate requested fields against edit metadata for each issue type.

When a bug update needs evidence, consult relevant monitoring MCP integrations such as Datadog, Firebase Crashlytics or another provider. If access or data is missing, ask for a redacted excerpt or link. Identify unverified links and separate observations from suspected causes. Do not copy secrets or private customer details into Jira.

## Preserve rich descriptions

For a targeted text change, retain the surrounding structure. For a full reformat, follow the requested template or use three top-level Atlassian Document Format (ADF) panels in this order.

| Bold opening paragraph | Panel type | Content |
| --- | --- | --- |
| Context | `note` | Existing context or background, impact and reproduction details |
| Acceptance Criteria / Definition Of Done | `success` | Each agreed condition as a separate bullet |
| Dev Notes (Optional) | `info` | Technical evidence, execution order, dependencies and original source links |

Keep ordered steps, nested lists, emphasis, code marks, regular links and Smart Links. Preserve additional sections as bold subsections. Use an inline card for an existing standalone source URL. Leave an empty paragraph under a required title when details are missing. Never invent criteria or links.

Use a writer that supports the target ADF structure. Follow its declared schema for document versus serialized JSON input. If rich content cannot round-trip safely, leave the description unchanged and give manual instructions. Never flatten a rich document to Markdown to force an edit.

## Apply approved changes

- Obtain approval for the specific targets, edits and evidence placement before writing. Recheck the version and target set immediately before each write. If they changed, pause and reconcile the difference before proceeding.
- Send only requested fields. A formatting request changes only the description. Use the supported Move workflow for hierarchy conversions and verify the resulting key and parent.
- Distinguish an attachment, an image embedded in a comment and a text comment. Check that the selected file exists and the tool supports binary upload and the requested placement. Never post a local path. If embedding is unavailable, ask before substituting a different placement. Keep the description intact for comment and attachment requests.
- After an ambiguous response, inspect the issue before retrying. Avoid duplicate comments and uploads. On partial failure, preserve successful updates and report pending keys separately.

## Verify the result

Refetch each target. Compare the approved changes and untouched fields with the snapshot. For the default template, verify three ordered panels, bold titles, preserved content and links. Inspect the rendered description when available and flag any unverified styling. Confirm attachments or embedded images on the intended issue. For hierarchy edits, compare the final child keys and count with the agreed set.

Return issue links, verified changes, discrepancies and any remaining manual steps. Do not report unverified writes as successful.
