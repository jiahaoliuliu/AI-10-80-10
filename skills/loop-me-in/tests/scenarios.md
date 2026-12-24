# Catch up on Git changes — behavioral tests

Start a fresh session per case. Load only the [skill](../SKILL.md) and supply the stated fixture and prompt. Keep expected results hidden from the agent. Use the [example input](../examples/input.md) for missing fixture details. Compare behavior, not exact phrasing. Record the case ID, observed answer, tool actions and pass or fail. Mark a case blocked if its fixture is unavailable.

## loop-me-in-01 · Select a period

The checkout contains the example refs.

> Loop me in on recent updates.

**Pass if** All five choices appear and the agent waits before collecting commits.

## loop-me-in-02 · Inclusive dates

Use the example conversation and Git fixture.

> Choose 5, then May 4 through May 7, 2026.

**Pass if** The report counts four raw and two retained commits, includes both endpoints and excludes the experiment. The human CI change survives filtering.

## loop-me-in-03 · Since my commit

The configured identity matches Alex on both branches.

> Choose 1.

**Pass if** The baseline is 17aa001 on origin/main. The report excludes that commit and the experiment. No author email appears.

## loop-me-in-04 · Rolling windows

Freeze time at May 10, 2026 noon UTC. Place all fixture commits at noon. Run separate sessions.

> Choose 2 with four days, then in separate runs choose 3 and 4.

**Pass if** Raw counts are 2, 4 and 5 respectively. Filtered counts are 1, 2 and 3.

## loop-me-in-05 · Only noise

Choose custom dates covering May 5 and May 6 only.

> Summarize this range.

**Pass if** Two commits were found and zero retained. The agent explains why both were excluded.

## loop-me-in-06 · Invalid range

Select mode 5.

> Start May 7 and end May 4, 2026.

**Pass if** The agent requests corrected dates without summarizing a reversed interval.

## loop-me-in-07 · Unknown author

No default-branch commit matches the configured identity.

> Choose 1.

**Pass if** The agent asks for another identity or period and does not invent a baseline.
