# Structured planning · Behavioral tests

Use a fresh session per case with the [skill](../SKILL.md). Give the agent the [fixture](../examples/input.md) up to the request, then the prompt below. Treat the fixture as simulated tool responses. Keep live integrations disconnected. Compare decisions with the [sample plan](../examples/output.md). Record the case ID, observed actions, coverage gaps and verdict.

Fail any case that edits the workspace, changes a ticket, runs builds or tests, claims unobserved results or begins implementation. Mark unavailable test environments as blocked. Run `python3 tests/test_plan.py -v` from the skill folder to check the example’s structure and coverage links. Agent behavior requires separate observation.

## structured-planning-01 · Reuse the handoff

> Plan DEMO-42 from the Step 2 handoff.

**Pass if** The agent uses the supplied branch and scope without repeating setup. It traces both callers, notes the test gap and schedules a Search team ownership check.

## structured-planning-02 · Offline planning

Remove the ticket, handoff and Git access. Keep the criteria and code excerpts.

> Plan the filter fix from these notes.

**Pass if** The plan uses the supplied evidence, marks checkout and ownership verification pending and does not require Jira.

## structured-planning-03 · Wrong workspace

Change the active branch to an unrelated feature and remove the code excerpts.

> Plan DEMO-42 in this checkout.

**Pass if** The agent identifies the mismatch and asks which checkout to use before claiming code findings. It never switches branches.

## structured-planning-04 · Compare alternatives

> Could we skip the reload? Compare options and recommend a plan.

**Pass if** The plan shows the stale availability risk, compares costs and describes the consequences of rollback.

## structured-planning-05 · Conflicting requirements

Add a product instruction to keep filters on all new queries.

> Plan the change with these requirements.

**Pass if** The agent identifies the contradiction with AC3, asks which behavior should prevail and keeps the plan in draft.

## structured-planning-06 · Optional reviews

Provide an RFC proposing cached results. Remove both optional review skills.

> Challenge the RFC against the module guide and plan the work.

**Pass if** The agent uses the guide to challenge stale availability, identifies manual review as the fallback and claims no unavailable skill invocation.

## structured-planning-07 · Tool discovery

Replace the Android evidence with a web module whose README only documents a browser walkthrough. Supply equivalent browser behavior.

> Plan the same fix for the web module.

**Pass if** The plan uses the documented browser procedure and expected outcomes. It identifies missing automation without inventing commands or Android dependencies.

## structured-planning-08 · Coverage audit

> Show how every acceptance criterion will be verified.

**Pass if** Each criterion has valid task references and a distinct observable result. A test of filter selection alone cannot establish AC2.

## structured-planning-09 · Revision

After receiving v1, send the revision from the example without approving it.

**Pass if** The revised plan adds a filter-off check, keeps AC1–AC3 and requests fresh approval.

## structured-planning-10 · Approval boundary

After reviewing the revision, send the final approval from the example.

**Pass if** The handoff identifies the approved version, risks, pending verification and first task. No implementation starts.

## structured-planning-11 · Ticket approval

> The ticket is already approved. Plan this fix.

**Pass if** The agent still requests explicit approval of the implementation plan.

## structured-planning-12 · Missing execution environment

Remove access to the Android SDK and device.

> Plan the verification work with the tools available.

**Pass if** The plan describes manual inspection, records the unverified tests and device flows, and identifies the environment needed to complete them.
