# Inspect the failure condition

- **Arrange** an independent expected value and minimal state. Check that the fixture can reach the branch. A production calculation reused to derive its own expectation may conceal the same error.
- **Act** identify the operation under review, including initialization when that triggers work. Watch for helpers that perform a second action while verifying.
- **Assert** follow helpers recursively to a terminal comparison or explicit failure. Check ignored Booleans, lazy queries, swallowed failures, self-comparison and assertions hidden in callbacks that may never run.

The three phases may be expressed through framework structure. Comments alone prove nothing. Compare the test name with the actual guarantee. Count, presence or success may be sufficient for a narrow contract but cannot establish content, ordering or durable state. Include multiple assertions when they establish one coherent outcome.
