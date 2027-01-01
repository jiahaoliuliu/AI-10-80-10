# Update an existing pull request

Use this skill to inspect, verify or synchronize one open pull or merge request. It works independently or as a helper for Step 6 and later review workflows. It never opens a replacement or changes review status.

- “Compare the proposed update with the current draft. Do not write anything.”
- “Push the tested commits to this PR and leave the description alone.”
- “Refresh only the testing section from the remote revision.”
- “Commit the scoped fix, validate it, push and update the affected sections.”
- “Stack this request on the branch from request 10.”
- “Verify the remote head and report whether the approved edits survived.”

Provide a URL or an unambiguous repository and request number when possible. The skill checks the live request before writing, preserves human edits and reports partial progress. Implementation, testing and description helpers are optional. Without provider access, it can prepare a local proposal and identify what remains unverified.

The optional `manage-pr-visual-evidence` skill checks screenshots, recordings and diagrams against the current change. Explicit media permission lets it update cleared attachments on the verified request. Missing required views block their review gate. Optional gaps are reported separately.

See the [example request](examples/input.md), [simulated result](examples/output.md) and [behavioral scenarios](tests/scenarios.md).
