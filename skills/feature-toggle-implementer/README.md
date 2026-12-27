# Implement a Boolean feature toggle

Use this skill to put a new feature behind a server-resolved Boolean or add a rollback control to an existing capability. One decision covers every entry point for the same behavior. The server owns targeting, cohort assignment and rollout percentages.

## Get started

From the repository root, install the specialist alone with `python3 install.py feature-toggle-implementer --agent codex`. Substitute `--agent claude-code` for Claude Code. You can also select it when installing `structured-implementation` interactively. To install the pair unattended, run

```sh
python3 install.py structured-implementation feature-toggle-implementer --agent codex --yes
```

## Describe the change

Give the agent the feature, owner, existing flag provider or a nearby example, and the expected disabled experience. Include the refresh policy and cleanup milestone if known.

> Gate Favorites behind the existing Boolean provider. Hide the button, block direct navigation and skip sync when disabled. Preserve saved items.

New features default to off. Replacement flows retain the previous path. When protecting existing behavior, confirm which fallback is safe. If the project lacks a provider, review the proposed integration before adding one.

## Review the result

Check every route and side effect, including background work. Verify how quickly rollback takes effect, who owns cleanup and what happens offline. Registration may remain unverified without registry access. The skill leaves remote configuration unchanged and returns evidence to the parent for Git operations.

[Agent instructions](SKILL.md) · [Example input](examples/input.md) · [Example output](examples/output.md) · [Behavioral tests](tests/scenarios.md)
