# Create a draft pull request

Use this skill to publish a tested branch as a draft pull or merge request. It can run independently or receive the comparison, validation report and public description from Step 6. The destination must support a protected draft at creation.

- “Open a draft against release/2 using the tested remote branch. Do not push.”
- “Push the tested commit to my fork and create a draft targeting the upstream project.”
- “Check whether this draft was created after the request timed out.”

A matching draft is reused. Publishing a branch, updating an existing request and applying metadata require their own authorization. Self-assignment defaults to off. The skill leaves branch setup, commits, continuous monitoring and review transitions to their respective workflow steps.

For text alone use `create-pull-request-description`. Without a provider connection, the skill can prepare the proposal and explain which checks remain.

See the [example request](examples/input.md), [simulated response](examples/output.md) and [behavioral scenarios](tests/scenarios.md).
