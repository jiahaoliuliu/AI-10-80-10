# Working on AI 10/80/10

Read [the project decisions](docs/decisions.md) for the full requirements and rationale.

## Scope and release order

- Build for Android developers. Keep foundational skills portable across stacks and agents that support `SKILL.md`.
- Work one workflow step at a time. Finish `onboard-me`, `loop-me-in`, `grill-me`, `create-jira-ticket` and `update-jira-ticket` before building the catalog and installer.
- Keep unrelated work out of commits. Never create drafts, push, open pull requests, publish or merge without explicit permission for the action.

## Skill changes

- Keep one directory per skill under `skills/<name>/`. Preserve core behavior, discover project conventions and respect explicit overrides. Ask when ambiguity remains.
- Provide `SKILL.md`, a reader-facing `README.md`, example inputs and outputs in `examples/`, and behavioral cases with expected outcomes in `tests/scenarios.md`.
- Remove personal and company-specific details from public material. Verify third-party rights, preserve required attribution and notices, link sources and document changes. Block publication if these requirements conflict.
- Check structure, links, metadata, privacy, behavior and installation. Report untested cases. Only mark a skill approved after the maintainer approves it.
- Support available integrations and a manual fallback. The optional guided workflow requires approval before ticket writes, implementation and merging.

- Step 5 ends with testing evidence. Step 6 owns authorized draft PR creation or reuse and live CI monitoring. Step 7 covers internal review. Step 8 requires mandatory checks before external review.

## Shared tooling

- Use standard skill metadata and a separate `catalog.json` for stage and step groupings, status, agents and dependencies. Keep Mermaid sources and exported diagrams for the full workflow and each step.
- Follow decisions 16–26 for the Python standard-library installer. Preview changes, protect local edits and never install external tools automatically.
- Keep this guidance and the decision record synchronized.
- Step 7 defaults to read-only inspection for standalone reviews and balanced corrections for full workflows. Preserve platform checks, revalidate corrections and require developer sign-off on the current comparison before Step 8. See decision 30.
- Step 8 separates internal approval from permission to mark ready and notify reviewers. Check CI on both sides of readiness and verify the current comparison before handing off to Step 9. See decision 31.
- Step 8 records the final implementation in the existing task note at verified readiness when authorized. See decision 32.
- Step 9 uses one read-only feedback watch for up to seven days by default, with immediate event checks and adaptive 5/30/60-minute polling. The coordinator checks each reviewer claim, alerts on conflicts and separates correction, exact reply and thread resolution approvals. Require all mandatory reviewers and green CI/CD before Step 10. See decisions 33–35.
- Step 9 separates approved parent fixes from dependent drafts. Assess scope before changes and preserve parent branches for Step 10 reconciliation. See decision 36.
- Steps 6 and 9 share one conflict owner. Prefer isolated rebase, guard published history and preserve stack boundaries. See decision 37.
