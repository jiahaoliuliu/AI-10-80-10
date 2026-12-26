# First response

The screen requests results on Back. Treating every request as a new search would clear the selection and violate AC1. The Search glossary distinguishes sorting from query text.

Should a sort change preserve the active filters? I recommend preserving them because the query stays the same and only display order changes.

# After the first answer

Sorting preserves the selection. Proposed wording for the Search glossary so far — “A new search starts when the submitted text changes.”

If I deliberately resubmit the same text, should the filters stay selected? I recommend keeping them because the query is unchanged even though a new request runs.

# Handoff after the second answer

**Decision.** Different submitted text starts a new search. Sorting and identical resubmissions keep the current selection. Reject the network-request rule because it also resets filters on Back.

**Proposed glossary entry** for `search/terms.md` in the Search context

> **New search** — A search with submitted text different from the previous query. Sorting or resubmitting unchanged text continues the same search.

**Checks.** For AC3, verify a changed query clears the selection and sorting or identical resubmission preserves it. Keep the Back check for AC1 and refresh availability for AC2. Preserving filters does not imply keeping cached rows.

**Open point.** Case and whitespace normalization remain unspecified. Ask before adding normalization rules. No ADR proposed for this reversible clarification. No files changed. The planner retains approval responsibility with the developer.
