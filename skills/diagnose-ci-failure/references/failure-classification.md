# Classify each distinct incident

Keep the failure category, ownership and confidence separate. A failing test can expose a production defect or a faulty expectation. The approved contract decides which behavior is correct.

| Category | Evidence to examine |
| --- | --- |
| Production code | Behavior contradicts acceptance criteria, trace reaches changed logic |
| Compilation | First compiler diagnostic, interfaces, generated sources and build target |
| Test implementation | Incorrect expectation, stale mock, data or fixture against approved behavior |
| Flaky test | Mixed outcomes on equivalent inputs, ordering, clocks, shared state and cleanup |
| Static analysis | Exact rule, affected line and baseline findings |
| Coverage | Executed paths, report production, collection and changed thresholds |
| Dependency | Lock changes, unavailable packages, integrity, repository availability |
| Infrastructure | Runner lifecycle, capacity, network or provider incident evidence |
| Resource exhaustion | Memory, disk, CPU and runtime limits, usage trend and input size |
| CI configuration | Triggers, filters, workflow conditions, matrix and environment wiring |
| Environment | Runtime, platform, locale, cache, timezone or version mismatch |
| Permissions | Missing grants, restricted forks, unavailable credentials or approvals |
| Integration conflict | Verified incompatibility between current source and target |
| External service | Specific dependency outage, quota, changed contract or rejection |
| Missing evidence | Missing report, empty suite, filtered or skipped mandatory case |
| Unknown | Evidence insufficient, contradictory or inaccessible |

## Ownership

Identify PR-introduced, pre-existing, integration-specific, test-owned, infrastructure-owned, external, shared or unknown. Record contributing factors separately. Compare the same job, test, inputs and environment. If the target already fails, check whether this change worsens the failure. Do not silently expand the PR to repair unrelated work. Existing required failures still block progression.

## Confidence

- **Confirmed** — Direct causal evidence, such as controlled reproduction or a verified provider termination event.
- **High** — Several independent observations converge, with a specific verification still missing.
- **Medium** — A plausible hypothesis with material alternatives.
- **Low** — Insufficient or conflicting evidence.

For intermittent tests compare isolated and suite runs, original and shuffled order, concurrency, seeds, timing, shared fixtures, outstanding callbacks, resource contention and external services. Separate product races from test instability. Preserve the first failure and subsequent passes.

For resource exhaustion inspect limits and usage, parallelism, dataset changes, allocation growth and comparable history. A memory error, timeout, cancellation or generic network message alone does not establish a transient infrastructure cause. Avoid arbitrary resource increases.
