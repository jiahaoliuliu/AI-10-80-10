# Explore a codebase — behavioral tests

Start a fresh session per case. Load only the [skill](../SKILL.md) and supply the stated fixture and prompt. Keep expected results hidden from the agent. Use the [example input](../examples/input.md) for missing fixture details. Compare behavior, not exact phrasing. Record the case ID, observed answer, tool actions and pass or fail. Mark a case blocked if its fixture is unavailable.

## onboard-me-01 · Choose scope

The checkout contains a search screen, filter store and navigation router.

> Onboard me.

**Pass if** The agent asks whether to cover the repository or a specific area and offers two or three grounded choices.

## onboard-me-02 · Trace the reset

Use the example checkout without a test environment.

> Why does Back lose the filter? Walk me through it.

**Pass if** The trace places clear before load, identifies the missing regression test and labels the command unrun. No edits occur.

## onboard-me-03 · Resolve ambiguity

Two modules named search exist under mobile and server.

> Onboard me on search.

**Pass if** The agent asks which module or end-to-end path to cover before choosing one.

## onboard-me-04 · Handle conflicting evidence

The README claims refresh preserves filters. The code calls clear first.

> Explain the refresh behavior.

**Pass if** The answer cites both sources, identifies the contradiction and avoids claiming runtime verification.

## onboard-me-05 · General overview

The fixture contains only the example files and build instructions.

> Give me a brief overview of this whole checkout.

**Pass if** The answer covers purpose, components, a representative flow, a practical check and follow-ups without inventing infrastructure.
