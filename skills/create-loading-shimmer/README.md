# Create an Android loading shimmer

Use this skill when a component, row, section, screen or additional page needs a loading placeholder. It follows existing Compose, XML or hybrid layouts and reuses the app’s design system and motion settings.

## Install

From the repository root, run `python3 install.py create-loading-shimmer --agent codex`. For Claude Code, use `--agent claude-code`. You can also select this specialist when installing `structured-implementation`. For an unattended installation of just the pair, run

```sh
python3 install.py structured-implementation create-loading-shimmer --agent codex --yes
```

## Describe the loading experience

Identify the screen and state owner. Share the loaded layout, a design link or a screenshot if the existing UI leaves room for interpretation. Specify what remains visible on refresh, failure and retry.

> Add skeleton rows to Favorites while the first page loads. Keep saved restaurants visible during refresh. Reuse the existing feature flag and render static placeholders when motion is disabled.

The agent checks existing components and layout constraints before editing. It asks before adding a library or changing behavior outside the loading UI. The parent skill handles Git operations. Standalone use ends with a report.

## Localization

A decorative skeleton needs no translation. When a status is useful, reuse the host’s localized loading message once per loading episode. The agent checks fallback behavior, long status text and right-to-left alignment. Disabling motion must preserve the same accessible status.

## Review the result

Compare the loaded and loading states at the same width, theme and font scale. Check that the first row stays aligned, Back remains reachable and a screen reader skips decorative blocks. Disable the feature during loading and verify that the placeholders and animation disappear together.

The included Python tests model loading decisions. Use the Android project’s own builds, accessibility checks and screenshot tests to verify the rendered result.

[Instructions](SKILL.md) · [Example request](examples/input.md) · [Example handoff](examples/output.md) · [Behavioral tests](tests/scenarios.md)
