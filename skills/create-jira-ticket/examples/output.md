# Example output

**Preview only. No issue was created.** The duplicate search found no matching issue in DEMO.

| Field | Proposed value |
| --- | --- |
| Project and type | DEMO · Bug |
| Summary | [Android] Keep “Open now” selected when returning from details |
| Platform and labels | Android · Android |
| Parent and uploads | None |

## Context

In Android test build 42, select “Open now,” open a result and press Back. The selection disappears and closed places appear. The same search should keep its filter and show current availability.

## Acceptance Criteria / Definition Of Done

- Returning from details keeps “Open now” selected.
- A place that closes while details are open disappears from the refreshed results.
- Starting a new search clears the selection.

## Dev Notes (Optional)

Observed May 7, 2026 at 14:05 UTC. The supplied excerpt shows `resume → filters=[]`. Monitoring was unavailable, so the excerpt has not been independently verified. The cause remains unknown.
