# Migrate Android navigation arguments

Use this skill to replace deprecated accessors, move argument ownership, adopt typed routes or validate inputs across one or more Android destinations. It traces both ends of a route, including callers outside the app that may still use an older format.

## Install

From the repository root, run `python3 install.py android-navigation-args-migrator --agent codex`. For Claude Code, use `--agent claude-code`. Select the skill interactively during installation of `structured-implementation`, or install the pair together.

```sh
python3 install.py structured-implementation android-navigation-args-migrator --agent codex --yes
```

## Describe the migration

Name the destination, old and new argument formats, supported callers and recovery policy. Include a reference route if your app uses several navigation patterns.

> Move Product Details from id to productId. Keep old notification links working. Reject conflicting IDs before loading data. Restore the last accepted product after a new Intent.

The agent classifies required, optional and defaultable fields. It updates readers before writers, checks old and new callers and records when compatibility code can be removed. For a batch, start with one representative screen.

## Review the handoff

Check which contracts changed, what happens to missing or malformed values and which inputs survive recreation. Review remaining deprecated references separately from supported legacy keys. The parent workflow handles commits and delivery. Standalone use ends with a report.

[Instructions](SKILL.md) · [Request](examples/input.md) · [Example handoff](examples/output.md) · [Behavioral checks](tests/scenarios.md)
