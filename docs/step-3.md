# Step 3 · Plan the task

[Step 2](step-2.md) left DEMO-42 in progress on its own branch. The ticket asks for a filter to survive a trip to the details screen. Would skipping refresh solve the bug? It would keep the selection, but a place that just closed could still appear as open.

Use [structured-planning](../skills/structured-planning/README.md) to work through that decision before changing code.

1. Read the [handoff and repository evidence](../skills/structured-planning/examples/input.md). Find the difference between returning to the same search and starting a new one.
2. Review the [proposed plan](../skills/structured-planning/examples/output.md). Trace all three criteria to a task and an observable check. Try removing the availability check and see which failure could go undetected.
3. Practice requesting a revision and approving the revised plan using the [behavioral tests](../skills/structured-planning/tests/scenarios.md).

The first 10% ends with an approved plan. Carry its task IDs and acceptance checks into implementation and final review. Give a separate instruction to start Step 4.

## After approval

With no plan-saving preference, the planner asks once whether to update the original Step 2 entry, use another existing note or skip documentation. It waits for your choice before accessing notes. A standing preference to save or skip bypasses that question. Step 2 journaling alone does not count as consent. See the [example handoff](../skills/structured-planning/examples/output.md).

## Optional reviews

For DEMO-42, try these two questions before approving the plan.

- **Can we skip refresh?** [Review the proposal](../skills/rfc-review/README.md) against AC2. Compare the [first verdict and the revision](../skills/rfc-review/examples/output.md).
- **Does changing sort order count as a new search?** [Challenge the design](../skills/grill-with-docs/README.md) against the glossary. Follow the [interview](../skills/grill-with-docs/examples/output.md) to see how the answer changes the checks for AC3.

Run `python3 install.py structured-planning --agent codex` to choose each companion independently. With `--yes`, optional skills are skipped unless selected explicitly. To install all three unattended, use `python3 install.py structured-planning rfc-review grill-with-docs --agent codex --yes`. Stage and full-catalog installs include all three as direct selections.
