# Refactor an Android ViewModel to MVI

Use this skill to standardize an existing API, migrate a few interactions to typed events, convert a screen to Model–View–Intent (MVI), or migrate several ViewModels in stages. It follows the host’s architecture and test tools.

## Install

From the repository root, run `python3 install.py mvi-viewmodel-refactorer --agent codex`. For Claude Code, substitute `--agent claude-code`. Select it independently during interactive installation of `structured-implementation`, or install the pair unattended with

```sh
python3 install.py structured-implementation mvi-viewmodel-refactorer --agent codex --yes
```

## Describe the migration

Identify the ViewModel, target contract, consumers and exclusions. Point to a maintained screen if several patterns coexist.

> Move Favorites refresh and row taps to onEvent. Keep the existing request ordering and navigation behavior. Update the screen and tests together. Leave the persistence layer alone.

The agent captures existing behavior before changing the API. It checks each increment against the same outcomes. If a target convention is unclear, it asks for a decision before introducing a new pattern.

## Review the handoff

Compare old and new inputs, visible state, request counts and effects. Check which consumers compiled, what still needs a device and when temporary adapters can be removed. For a batch, start with one representative screen. The parent handles Git and journal operations. Standalone use ends with the report.

[Instructions](SKILL.md) · [Request](examples/input.md) · [Example handoff](examples/output.md) · [Behavioral checks](tests/scenarios.md)
