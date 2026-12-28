# Migrate an Android screen to Compose

Use this skill when replacing a View, XML screen or dialog, or when moving Compose content out of an existing host. A screen can use Compose throughout and still need its Fragment for navigation or results.

## Install

From the repository root, run `python3 install.py fully-composable-screen-migrator --agent codex`. For Claude Code, use `--agent claude-code`. Select the skill when prompted by the interactive installer for `structured-implementation`, or install both together.

```sh
python3 install.py structured-implementation fully-composable-screen-migrator --agent codex --yes
```

## Describe the migration

Name the screen, its entry points, the behavior to preserve and any exclusions. Include a reference screen and available build or device checks.

> Move the Favorites list to Compose. Keep the Fragment, deep links and existing ViewModel. Preserve scroll position and retry behavior. Keep the XML path available for rollback.

The agent chooses a component, screen, simple modal, rich modal, independent modal or approved navigation cluster. It captures the current behavior, then replaces one testable piece at a time.

## Review the rollout

For a high-impact replacement, check that the existing availability gate still controls access. A separate Boolean migration flag selects Compose only when enabled. Missing configuration falls back to the legacy path. Check both routes and confirm rollback before rollout. Legacy removal needs separate approval after the rollback window closes.

Review recorded evidence and pending device checks separately. The parent workflow handles commits and delivery. Standalone use ends with a migration report.

[Instructions](SKILL.md) · [Request](examples/input.md) · [Example handoff](examples/output.md) · [Behavioral checks](tests/scenarios.md)
