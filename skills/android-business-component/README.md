# Build an Android business component

Use this skill when a component combines data, business rules and interactions. A restaurant card might open details, display optional benefits and let users save a favorite. For an icon with a tap callback, use the Android feature scaffolder.

## Install

From the repository root, run `python3 install.py android-business-component --agent codex`. For Claude Code, substitute `--agent claude-code`. You can also select this specialist independently when installing `structured-implementation`. For unattended installation of the pair, run

```sh
python3 install.py structured-implementation android-business-component --agent codex --yes
```

## Give the agent a starting point

Identify the host, contract, design reference, state owner and actions. Explain what happens when data is missing or the feature is disabled.

> Reuse the restaurant row in Search. Add benefit tags and a favorite action. Keep the row and heart independently accessible. A failed save must preserve the previous value and allow retry.

The agent checks existing components before adding code. It follows the host’s Compose, Views or hybrid conventions. A local typed model is sufficient when there is no remote contract. If a design integration is unavailable, supply a screenshot or identify a comparable screen.

## Localization

The card keeps restaurant names and server-localized labels intact. The host resolves app-owned text, including separate spoken actions for adding and removing a favorite. Format prices using the display locale and supplied currency. Check sparse layouts and long translations alongside normal data.

## Review the result

Check the reuse decision, mapping evidence, accessibility and event ownership. Disable Favorites during an update and confirm restaurant details still work. Check which tests ran and which still need a device. Standalone use ends with a report. The parent handles Git and journal updates.

[Instructions](SKILL.md) · [Request](examples/input.md) · [Handoff](examples/output.md) · [Behavioral checks](tests/scenarios.md)
