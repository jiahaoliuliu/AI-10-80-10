# Compare guarantees across revisions

For deleted, renamed, disabled or rewritten tests, describe the old trigger and failing observation. Locate equivalent protection at the current revision, including parameterized cases and changed shared helpers. Inspect relaxed matchers, broader exception handling, updated snapshots, missing negative checks and filters that remove discovery.

Only recommend consolidation when trigger, protected outcome and failure mode coincide. Keep intentional overlap across different boundaries. Redundancy is advisory. Explain any approved requirement change before treating removed behavior as a regression.

On re-review preserve finding IDs. Mark resolved, still present, superseded or unverified. Reassess neighboring cases and changed helpers. A better assertion can resolve a design gap while execution remains pending.
