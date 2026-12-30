# Scaffold an Android feature

Use this skill when a task introduces a component, screen, Gradle module or complete Android feature. It follows existing project conventions and works without a shared template library.

## Get started

From the repository root, install just the specialist with `python3 install.py android-feature-scaffolder --agent codex`. For Claude Code, substitute `--agent claude-code`. To install the parent and scaffolder unattended, run:

```sh
python3 install.py structured-implementation android-feature-scaffolder --agent codex --yes
```

When installing `structured-implementation` interactively, accept or decline the Android option. Installing the entire middle stage includes all Step 4 specialists.

## Choose a scope

- **Component** — Add a favorite toggle to an existing row. Let the host own its state.
- **Screen** — Add a destination to an existing feature and wire navigation and Back.
- **Feature module** — Register a buildable module using existing plugins and consumer conventions.
- **Full feature** — Implement a user journey across the layers it actually needs.

Provide an entry point and expected behavior. Include any API contract, persistence requirements and available design evidence. The agent can use neighboring screens if design tools are unavailable. It should flag uncertain contract semantics before generating affected behavior.

> Scaffold a favorite toggle for the restaurant row. Use the existing Views pattern, keep state in the host and disable interaction while saving. Leave networking and storage unchanged.

## Localization

For a new screen, identify the module that owns the strings. For a reusable control, follow the host’s existing label contract. The agent checks that visible and accessible text updates after a locale change, count labels use plurals and long translations fit. Generated outputs stay untouched.

## Review and resume

Check the reference feature, affected variant, host build and acceptance evidence. A missing device leaves UI tests pending. For a retry, provide the same task and identify any edits since the last run. A complete repeat should leave the diff unchanged.

Standalone use ends with a report. When the parent skill runs the workflow, it handles commits, pushes and optional notes. Step 6 handles draft PRs.

[Agent instructions](SKILL.md) · [Example input](examples/input.md) · [Example output](examples/output.md) · [Behavioral tests](tests/scenarios.md)
