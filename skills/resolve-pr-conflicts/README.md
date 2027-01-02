# Resolve PR conflicts

Use this optional helper from Step 6 or Step 9, or ask directly.

- “Check whether PR 42 conflicts with its target.” Private inspection only.
- “Show me the resolution for PR 42 before applying it.” Review the proposed changes by file.
- “Rebase PR 42 in isolation. Resolve safe conflicts locally and stop before pushing.” Keep a candidate for inspection.

The resolver notifies you first. Authorized automatic mode handles proven low-risk cases. Ambiguous behavior requires your decision. Replacing a published branch requires explicit permission and a guard against concurrent pushes. A moving target can trigger up to two necessary restarts. The resolver never merges a PR or rewrites child branches automatically.

See the [instructions](SKILL.md), [integration safeguards](integration.md), [Favorites example](examples/favorites.md) and [behavioral scenarios](tests/scenarios.md).
