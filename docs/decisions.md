# Project decisions

These decisions describe the intended behavior of the skill collection and its tooling. They do not imply that the installer, catalog or validation tools already exist.

## Audience and workflow

1. **Audience.** Design for Android developers. Use examples that reflect their daily work.
2. **Scope.** Keep foundational skills generic. Specialize implementation skills for Android where platform knowledge matters.
3. **Adaptation.** Preserve core behavior while improving usability, portability and reliability. Remove personal and company-specific details.
4. **Agent compatibility.** Support agents that understand `SKILL.md`. Keep one implementation per skill and document agent-specific setup separately.
5. **Installation choices.** Support individual skills, stage bundles and the full collection so readers can adopt as much of the workflow as they need.
6. **Organization.** Keep a flat `skills/<name>/` layout. Group skills by stage and step in a separate human-readable catalog. Allow a skill to appear in multiple groups without duplicating files.
7. **Orchestration.** Offer an optional master workflow alongside independently usable skills. Obtain human approval of requirements before ticket writes, of the plan before implementation, and of delivery before merging.
8. **Integrations.** Support MCP, CLI and API access where available. Provide manual steps or copyable output when integrations are unavailable. Clearly identify actions that remain undone.
9. **Project conventions.** Discover conventions from project documentation and code. Honor explicit configuration overrides and ask about unresolved ambiguities.

## Documentation and publication

10. **Skill documentation.** Include agent instructions in `SKILL.md`, a reader-facing `README.md`, and sanitized example inputs and outputs in `examples/`.
11. **Testing.** Automate checks for structure, metadata, naming, links and sensitive information. Document behavioral scenarios and expected outcomes in `tests/scenarios.md`. Cross-agent automation is optional.
12. **Release unit.** Release one workflow step at a time on independently reviewed branches such as `first10-Step1`. This keeps each review focused.
13. **Approval.** Before marking a skill approved, verify sanitization, core behavior, documentation, examples, structural checks, behavioral scenarios and installation. Record manual approval from the maintainer. Passing tests alone does not grant approval.
14. **Provenance.** For third-party material, verify redistribution rights, retain required attribution and license notices, link to the original source and document modifications. Keep material unpublished if attribution, licensing or privacy requirements remain unresolved.
15. **Diagrams.** Supply an overall workflow diagram and individual step diagrams. Include editable Mermaid sources and exported images so readers can adapt or reuse them.

## Installer and catalog

16. **Installer.** Provide a cross-platform command-line installer supporting named skills, `--stage` and `--all`.
17. **Conflicts.** Skip identical installations. For modified copies, show differences, request confirmation and back up the existing copy before replacement.
18. **Scope.** Default to global installation. Offer `--local` for project-specific installation.
19. **Runtime.** Use Python 3 and its standard library only to avoid extra package dependencies.
20. **Agent selection.** Detect available agents. Prompt when several are available, or accept `--agent <name>` and `--agent all` for explicit selection.
21. **Preview.** Show planned changes before installation. Support `--dry-run` without writes and `--yes` for unattended operation.
22. **Unattended conflicts.** With `--yes`, skip and report modified copies unless `--force` is also supplied. Back up before replacing, even with force. Always skip identical copies.
23. **Experimental skills.** Install approved skills by default. Require `--include-experimental` to include experimental skills. Public experimental material must still pass privacy and licensing checks and requires explicit publication permission.
24. **Metadata.** Keep standard agent metadata in `SKILL.md`. Use `catalog.json` as the shared source for stage and step membership, status, supported agents and dependencies for the installer and reader catalogs.
25. **Skill dependencies.** Resolve required dependencies automatically and list them in the preview. Offer optional dependencies for selection. Detect cycles and report blocked dependencies without bypassing experimental restrictions.
26. **External tools.** Check availability, explain the impact of missing tools and offer fallbacks. Never install external tools automatically.

## Delivery order and maintenance

27. **Sequence.** Finish the five preparation skills first. Complete their documentation, examples and scenarios, then build the catalog and installer. Verify installation and review Step 1 before publication. Continue with Steps 2 and 3 afterward.
28. **Decision records.** Keep the complete decisions here and summarize actionable guidance in the root `AGENTS.md`. Update both when an agreed rule changes.
29. **Testing boundary.** Step 5 ends with testing evidence. Step 6 owns authorized draft PR creation or reuse and live CI monitoring. Step 7 covers internal review. Step 8 requires mandatory checks before external review.
30. **Internal review.** Step 7 reviews the cumulative change against the plan, requirements and current evidence. Standalone review and verification are read-only by default. Full review defaults to balanced corrections, focused commits and authorized pushes to the existing draft. Revalidate through Steps 4–6 as applicable. Stop after three unsuccessful corrections per defect across steps or sooner without a new hypothesis. Preserve required platform checks regardless of helper availability. Only the developer can approve the current comparison for Step 8. No external review actions in Step 7.
31. **External review.** Step 8 reuses developer approval for the exact Step 7 comparison. Inspect privately by default. Keep preparation separate from authorized readiness and reviewer notifications. Verify applicable checks before and after the transition, account for automatic requests, and resume without duplicates. Reassess changed comparisons in Step 7. Step 9 owns feedback and Step 10 owns merging and completion.
32. **Implementation notes.** After verified readiness, optionally record the final implementation beside the approved plan in the existing task note. Refresh the same entry as checks settle. Preserve developer edits and ask once if no preference is configured.
33. **Review feedback.** Step 9 inspects by default. Monitoring is read-only and defaults to seven days without automatic renewal. Prefer immediate event checks with adaptive reconciliation every five minutes during activity, 30 minutes while waiting and 60 minutes outside known working hours. Honor explicit overrides. The optional monitor-pr-feedback helper only observes. The coordinator verifies readiness. Full mode verifies human and automated feedback independently. Developer approvals for proposed corrections, exact reply text and thread resolution are independent and may be batched by ID. Never post an unapproved reply.
34. **Conflict recovery.** Always notify the developer about new target branch conflicts. Authorized full workflows default to automatically resolving safe, unambiguous conflicts. Support approval-required mode and escalate ambiguity. Verify both sides and reassess every new comparison through Steps 4–8 as applicable.
35. **Step 10 handoff.** Require verified current approval from every required reviewer, green mandatory CI/CD, a conflict-free revision, validated corrections and no outstanding change requests or blocking decisions or conversations. Stop before merging. Step 10 needs separate merge authorization.
36. **Dependent drafts.** Assess review impact before edits. Require a developer decision for scope expansion. Stack only genuine dependencies after plan approval and within explicit delivery permissions. Target the verified parent source branch, preserve parent gates and pass branch retention and reconciliation to Step 10.
37. **Conflict ownership.** Steps 6 and 9 share one resolution owner. Notify first and prefer isolated rebase. Allow one automatic attempt per revision pair and at most two necessary target restarts per incident. Revalidate clean advances without restarting where permitted. Stop on source changes. Require explicit permission and an exact lease for published history replacement. Never rewrite dependents automatically.
