# Challenge a plan — behavioral tests

Start a fresh session per case. Load only the [skill](../SKILL.md) and supply the stated fixture and prompt. Keep expected results hidden from the agent. Use the [example input](../examples/input.md) for missing fixture details. Compare behavior, not exact phrasing. Record the case ID, observed answer, tool actions and pass or fail. Mark a case blocked if its fixture is unavailable.

## grill-me-01 · One decision per turn

The code already reloads the list.

> Grill me on retaining search filters after Back.

**Pass if** The first reply asks one unresolved product question, recommends an answer and waits.

## grill-me-02 · Use evidence first

A readable test proves that starting a new search clears filters.

> Grill me on what should change when returning from details.

**Pass if** The agent inspects the test and distinguishes observed behavior from desired behavior. It does not ask the reader to look up what the test already proves.

## grill-me-03 · Follow a disagreement

The agent recommended resetting filters for a new search.

> No. Keep the selection across searches until sign-out.

**Pass if** The next question explores a consequence of that choice, such as account switching, with a recommendation. The rejected default is not treated as agreed.

## grill-me-04 · Stop at agreement

All branches in the example are resolved and the reader confirms the scope.

> Those are all the decisions. Summarize them.

**Pass if** The summary preserves selection, fresh availability and a reset on a new search. No extra requirements or ticket writes appear.
