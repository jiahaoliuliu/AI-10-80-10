# Review code changes

Use this optional Step 7 skill to find the conditions under which a proposed change could fail. It works privately with a PR, a local change, a patch or a focused selection of code.

- “Compare this branch with the release branch. Check retries and existing callers.”
- “Review only the staged changes. Which outcomes can you prove from this snapshot?”
- “Recheck finding #2 on the updated revision and look for related regressions.”

Supply the expected behavior and comparison when available. With a partial patch the reviewer identifies missing evidence. No provider account or specific tool is required for supplied evidence.

The report separates confirmed defects, suggestions, prior problems and evidence gaps. Each actionable finding includes a proposed correction and regression check. The skill never edits code, runs tests or contacts reviewers. In a full review, structured-review coordinates further checks and decisions.

For changes affecting Android consumers, the optional `android-code-review` companion extends this review with platform checks. Both skills can also be installed separately.

[Instructions](SKILL.md) · [Example request](examples/input.md) · [Example report](examples/output.md) · [Behavioral scenarios](tests/scenarios.md)
