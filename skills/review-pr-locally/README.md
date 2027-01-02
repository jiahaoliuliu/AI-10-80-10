# Review a PR locally

Get a private, revision-specific review with the developer's checkout left intact. Use independently or as an optional input to Step 7. A provider account is only needed for live request data.

- “Inspect the request and tell me which modules changed.”
- “Review this branch against the release branch. Separate inherited changes.”
- “Verify these comments against the current request without posting anything.”

Review uses existing evidence by default. Ask explicitly for focused validation in a trusted, isolated environment. Fetching missing history and creating worktrees require permission. Corrections and review decisions remain with the caller.

The optional [Git inventory helper](references/git-comparison.md) needs Python 3.9+ and Git with lazy fetching disabled via the supported command option. Manual inspection and supplied patch review remain available without the helper.

[Instructions](SKILL.md) · [Example input](examples/input.md) · [Example result](examples/output.md) · [Behavioral scenarios](tests/scenarios.md)
