# Create a Jira ticket

Use this when the team agrees on the desired behavior and needs a new Jira issue. Provide the project, issue type, platform and acceptance criteria. For a subtask, include the parent key. For a bug, include reproduction steps, the build and an incident window if known.

The agent checks for duplicates and shows a preview. Review the destination, labels, fields and attachments before authorizing creation. Android, iOS and Backend work use the matching summary prefix by default. A confirmed duplicate is a reason to consider updating the existing issue instead.

## Access and fallback

Use an authenticated Jira CLI when available. Jira MCP or an authorized API can handle unsupported operations. Without write access, expect manual instructions. Monitoring services such as Datadog and Firebase Crashlytics require separate access. Share only redacted evidence suitable for the issue audience.

## Try it safely

Copy this directory into your agent’s skills directory. Select `create-jira-ticket` or invoke `$create-jira-ticket` in Codex. Use the fictional fixture below with integrations disabled. Never send these sample keys to a real service.

[Sample input](examples/input.md) · [Expected output](examples/output.md) · [Behavioral tests](tests/scenarios.md) · [Agent instructions](SKILL.md)
