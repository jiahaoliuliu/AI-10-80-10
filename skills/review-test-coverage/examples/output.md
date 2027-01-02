# Private review of B to H

## #1 — A rejected save could still change membership

**Major · High confidence · Required R1 · Partial protection · Passed on H**

The rejection check in tests/save/reject protects the failure signal. Removing restoration from favorites/save would leave that signal intact. This hypothetical change shows why executing every line cannot establish the stored outcome. The evidence does not establish a production failure.

Proposed integration check with the real store and a controlled service response:

- **Arrange** an absent item and a definitive rejection.
- **Act** by saving once.
- **Assert** failure and unchanged membership from an independent store read.

Preserve the existing assertion. Review complete for R1 using supplied evidence only. Return the missing assertion to Step 5 through the caller.
