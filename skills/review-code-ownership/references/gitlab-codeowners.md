# GitLab ownership

Use the target branch. Search CODEOWNERS, docs/CODEOWNERS and .gitlab/CODEOWNERS in that order. Inspect the first applicable file and check version and feature availability. Distinguish matched paths from required approvals. Verify branch protection and Code Owner approval settings before claiming enforcement.

Treat entries before named sections as a separate unnamed section. Combine repeated section names case-insensitively. Evaluate each applicable section independently. Use the last match within that section, inheriting section owners when the entry supplies none. Preserve optional sections, default owners and required approval counts. Do not collapse a multi-section result to one team.

For example, an unsectioned * assigned to a general group and a matching /store/ in a Commerce section can both contribute. A later rule in Commerce can change that section without replacing the general group.

Check root anchoring, nested directories, dotfiles and recursive patterns under the deployed matcher. Use a trailing directory slash when assessing descendant coverage. On versions supporting exclusions, account for exclusions within each section independently. Do not assume a later include cancels an exclusion. Mark uncertain version-dependent matches unverified.

Inspect existing eligibility evidence for referenced groups, project access, direct versus inherited membership and applicable roles. Keep the required count and number of eligible approvers separate. Missing group visibility is insufficient evidence of an invalid owner.

Use the official [overview](https://docs.gitlab.com/user/project/codeowners/), [syntax reference](https://docs.gitlab.com/user/project/codeowners/reference/) and [advanced matching guidance](https://docs.gitlab.com/user/project/codeowners/advanced/) for the applicable instance.
