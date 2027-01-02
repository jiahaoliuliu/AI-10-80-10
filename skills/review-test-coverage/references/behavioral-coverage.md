# Map behavior to protection

Enumerate required outcomes before reading test names. For each record the entry point, starting state, trigger, expected observation and consequence of failure. Label mandatory obligations and advisory risks separately. Check existing tests outside the diff, parameter sets, shared helpers and downstream suites.

Prioritize plausible failures. Consider success, rejection, empty or malformed input, exact boundaries, repeated operations, state changes, concurrent completion, cancellation, rollback and supported older consumers. Pick only cases that change a decision or consequence.

For new features trace the approved Boolean default, missing configuration, both states, alternate entry points and rollback with pending work. Look for an assertion that disabled paths avoid unintended effects. Leave cohort selection to the server. Avoid demanding a new flag for a pure fix.

Where requirements and implementation disagree, preserve the agreed expectation and flag the conflict. If no approved expectation exists, label assumptions and request the decision that changes coverage.
