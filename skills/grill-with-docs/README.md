# Challenge a design against its documentation

Use this interview to compare a design with the language and prior decisions of the project.

> Challenge the filter reset rule against our glossary. Recommend how to handle a change in sort order.

Planning is read-only. To save a definition later, start a separate documentation task and specify the permitted file and change. For example, “Update only the agreed definition of New Search in the search glossary.”

## Get started

Run `python3 install.py grill-with-docs --agent codex` from the repository root or select it when installing `structured-planning`. For Claude Code, use `--agent claude-code`. No external service is required. Provide the design, relevant glossary or decision records, and code excerpts when repository access is unavailable.

> $grill-with-docs Challenge our definition of a new search against the glossary. Keep all suggestions in the conversation.

Answer one question at a time. Ask to pause for a summary of pending choices. Look for an explanation of how each decision affects the plan. A proposed architecture decision record needs a costly reversal, a rationale that would surprise future readers and a meaningful alternative.

[Sample request](examples/input.md) · [Interview and handoff](examples/output.md) · [Behavioral tests](tests/scenarios.md) · [Agent instructions](SKILL.md)

## Attribution and changes

Copyright (c) 2026 Matt Pocock. Adapted under the [MIT License](LICENSE) from [mattpocock/skills at e3b90b5](https://github.com/mattpocock/skills/tree/e3b90b5238f38cdea5996e16861dcae28ef52eda/skills/engineering/grill-with-docs).

The [interview instructions](SKILL.md) add read-only planning, separate authorization for documentation changes, discovery of equivalent project conventions and a structured handoff. The [glossary template](CONTEXT-FORMAT.md) and [decision template](ADR-FORMAT.md) are unchanged from that revision.
