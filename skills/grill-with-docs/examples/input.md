# DEMO-42 · What starts a new search?

Use only this fictional context. No live services are needed.

- The planner asks for a read-only interview. AC3 requires clearing the selection on a new search. AC1 preserves it on Back. AC2 requires current availability.
- The context map points to the Search glossary in `search/terms.md`. It defines a query as the submitted search text. Sorting changes display order. “New search” is undefined.
- The accepted search guide says changing the query starts a new search. It says nothing about sorting.
- The proposed design treats every network request as a new search. The existing screen requests results on Back and on sort changes. A request can use the same query.

## First turn

> Challenge the proposed reset rule against the Search glossary. Recommend how to treat sorting.

## After the first question

> Sorting should keep filters. A new search requires different submitted text.

## After the follow-up

> Submitting the same text again should also keep filters. Pause here and give the planner the decisions and proposed wording.
