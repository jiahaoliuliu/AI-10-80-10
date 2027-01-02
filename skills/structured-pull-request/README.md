# Structured pull request

Step 6 turns Step 5 evidence into a draft pull request or merge request and follows CI through to internal review. Use it with any application stack. Live operations need authorized access to the relevant host and CI service. Without access, prepare copyable Markdown and identify remaining work.

When installed, the optional `create-pull-request-description` skill prepares the title and body from the same evidence. Without it, Step 6 uses its bundled guide.

The optional `create-pull-request` skill checks for existing requests, publishes an authorized new draft and verifies it before Step 6 follows CI. For an existing request, the optional `update-existing-pr` skill synchronizes only the authorized changes and verifies the result. These helpers can be installed independently.

The optional `monitor-pr-ci` helper checks the live revision and deferred tests. A status question is read-only. During an active watch, safe recovery is enabled by default within your permissions. Say “observe only” or disable retries, stalled-job restarts or conflict handoffs individually. The default watch lasts up to 60 minutes with two infrastructure retries per incident. The optional resolve-pr-conflicts helper owns isolated rebase recovery and its separate moving-target budget.

The optional `diagnose-ci-failure` skill compares job evidence, baseline results and approved behavior. It returns a diagnosis and next action using the same incident history. The monitor owns infrastructure recovery.

The optional `manage-pr-visual-evidence` skill checks screenshots, recordings and diagrams against the current change. Explicit media permission lets it update cleared attachments on the verified request. Missing required views block their review gate. Optional gaps are reported separately.

## Try it

- “Prepare a PR description from my current diff and the testing report. Do not publish.”
- “Create or update the draft for this tested branch, then follow CI. Report failures without rerunning anything.”
- “Check this merge request once. Do not change anything.”

Provide an issue or branch, the intended target and any execution limits. A standalone request works without the preceding skills. The agent checks available evidence before claiming readiness. The host’s draft capability and project rules determine which actions are possible.

The [description guide](assets/pr-description.md) includes the general logic, an interaction sequence, optional visual evidence immediately after the changes, and an opt-in AI disclosure. Commit history stays in the hosting service. The [example request](examples/input.md) and [example result](examples/output.md) illustrate a draft with an existing comparison. See the [behavioral checks](tests/scenarios.md) for recovery and stop conditions.
