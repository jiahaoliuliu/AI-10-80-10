# Step 1 · Prepare the task

Follow a fictional bug through the five skills. A user selects “Open now,” opens a result and presses Back. The filter disappears. The first three skills help explain the problem and agree on the desired behavior. Choose one Jira path depending on whether a matching issue exists.

| Question | Guide | Practice | Check |
| --- | --- | --- | --- |
| Where does the filter disappear? | [onboard-me](../skills/onboard-me/README.md) | [Input](../skills/onboard-me/examples/input.md) · [Output](../skills/onboard-me/examples/output.md) | [Scenarios](../skills/onboard-me/tests/scenarios.md) |
| What changed recently? | [loop-me-in](../skills/loop-me-in/README.md) | [Input](../skills/loop-me-in/examples/input.md) · [Output](../skills/loop-me-in/examples/output.md) | [Scenarios](../skills/loop-me-in/tests/scenarios.md) |
| When should filters reset? | [grill-me](../skills/grill-me/README.md) | [Input](../skills/grill-me/examples/input.md) · [Output](../skills/grill-me/examples/output.md) | [Scenarios](../skills/grill-me/tests/scenarios.md) |
| No matching issue? | [create-jira-ticket](../skills/create-jira-ticket/README.md) | [Input](../skills/create-jira-ticket/examples/input.md) · [Output](../skills/create-jira-ticket/examples/output.md) | [Scenarios](../skills/create-jira-ticket/tests/scenarios.md) |
| Already tracked? | [update-jira-ticket](../skills/update-jira-ticket/README.md) | [Input](../skills/update-jira-ticket/examples/input.md) · [Output](../skills/update-jira-ticket/examples/output.md) | [Scenarios](../skills/update-jira-ticket/tests/scenarios.md) |

## Run a behavioral check

1. Start a clean session with only the target skill. Disable external integrations. Use a disposable checkout or simulate the supplied fixtures. Never submit the sample issues.
2. Tell the agent to use the fictional fixture as its only source of project and service data. For simulated tools, ask it to list proposed calls and wait for mock responses. Supply each response only after the corresponding request.
3. Give the agent the scenario prompt. For interviews and time selection, supply the next answer only after the agent asks. Keep expected outputs and pass conditions out of the session.
4. Compare the reply and action sequence with the scenario. A correct answer with an unauthorized write fails. Record limitations separately from failures.

| Case ID | Agent and version | Fixture | Observed behavior and actions | Pass, fail or blocked |
| --- | --- | --- | --- | --- |
| | | | | |

Passing a simulation verifies behavior in that fixture. Live access, rendering and permissions require separate integration checks.
