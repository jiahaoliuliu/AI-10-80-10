# Choose the narrowest reliable proof

Classify by the observed behavior. Isolate calculations and transitions in unit tests. Use integration or contract checks for real data transformations, storage and service boundaries. Use UI tests for observable interactions and end-to-end checks for critical cross-system journeys. Explain what each additional layer would catch.

For an uncovered risk first consider improving an existing assertion, then a targeted automated case. Where available, prefer automated device or environment checks over manual work. Reserve manual validation for a remaining gap with explicit setup, action, expected result and evidence. A plan alone proves no execution.
