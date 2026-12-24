# Update a Jira ticket

Use this when the issue already exists. Supply the key, the exact change and its destination. Name any child issues in scope. A description edit, a comment and an attachment are distinct operations.

Review the proposed difference before approving a write. The agent checks for intervening edits, changes only the authorized fields and reads back the result. A formatting-only change should preserve links, code, lists and unrelated metadata.

## Access and fallback

Use an authenticated Jira CLI when available. Jira MCP or an authorized API can handle unsupported operations. Without write access, expect manual instructions. Monitoring services such as Datadog and Firebase Crashlytics require separate access. Share only redacted evidence suitable for the issue audience.

## Try it safely

Copy this directory into your agent’s skills directory. Select `update-jira-ticket` or invoke `$update-jira-ticket` in Codex. Use the fictional fixture below with integrations disabled. Never send these sample keys to a real service.

[Sample input](examples/input.md) · [Expected output](examples/output.md) · [Behavioral tests](tests/scenarios.md) · [Agent instructions](SKILL.md)
