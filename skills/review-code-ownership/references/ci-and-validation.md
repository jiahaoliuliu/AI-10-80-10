# Reconcile ownership checks

Inspect existing reports from CI, diagnose-ci-failure, provider diagnostics, bot comments or team validators. Confirm repository, target, head, checked tree or merge parents, configuration revision, matcher version, paths evaluated, exclusions and actual outcome. Keep provider review routing distinct from a validator that checks the proposed tree or enforces stricter policy.

Reproduce the reasoning for each flagged path against the relevant policy. Check whether a failed path moved, whether configuration changed since the report and whether the validator covered the full inventory. A stale report cannot justify an edit. A green check that omitted a module does not validate it.

Separate syntax errors, unloaded rules, missing matches, invalid principals, insufficient access and unavailable evidence. If a custom validator and a provider disagree, explain the differing inputs or semantics and report any unresolved conflict. Request existing evidence or route additional authorized validation through the caller to Steps 5 or 6. Do not start jobs, change permissions or weaken validation.
