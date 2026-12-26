# Review an engineering proposal

Use `rfc-review` before committing to a design. The review identifies what could go wrong, which requirements are affected and what evidence would close each finding.

## Get started

From the repository root, run `python3 install.py rfc-review --agent codex`. For Claude Code use `--agent claude-code`. You can also select this companion when installing `structured-planning`.

> $rfc-review Review revision 1 of the search proposal against DEMO-42. Show any blockers and the smallest change that would resolve each one.

Provide a document or pasted text, its revision if known and the agreed outcomes. Markdown, Word, PDF, Jira, Confluence and Google Docs depend on the readers available in your session. No live integration is required for pasted text. Share a relevant excerpt or export if the source is inaccessible. Keep credentials out of the request.

## Act on the verdict

Start with P1 blockers. For P2 risks and P3 improvements, check who will follow up and when. A missing diagram may leave a question open even when the prose looks complete. Ask for a second review of the revised section using the original finding IDs.

A verdict of Ready or Ready with conditions informs the plan. Not ready or Insufficient evidence keeps affected work in draft. Review never changes the source or authorizes implementation.

[Sample request](examples/input.md) · [Review and reassessment](examples/output.md) · [Behavioral tests](tests/scenarios.md) · [Agent instructions](SKILL.md)
