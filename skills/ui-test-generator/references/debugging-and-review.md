# Debugging and review

Capture the first failure with environment, revision, fixture identity, timing and sanitized screenshots, traces, recordings or logs where available. Protect secrets and private data. Keep evidence local.

Trace external setup through the triggering interaction to the visible result. Inspect helpers and shared callers. Distinguish a product defect from a stale selector, invalid fixture, race, visual change, missing infrastructure, transport error or failed cleanup. Reproduce suspected order dependence by running predecessor and successor together, then individually. Compare with a clean environment when relevant.

Correct test issues without weakening expectations. Avoid sleeps, arbitrary timeout increases, repeated clicks, blanket exception handling, disabled synchronization or silenced tests. If the behavior cannot be observed reliably, propose a minimal testability improvement or a lower-layer check and record the remaining UI gap.

Run affected cases and suite after corrections. For confirmed instability target 30–50 independent retry-free attempts when practical, adjusting to project limits and risk. Check runner and CI retries. Record actual sample size, first-attempt failures and unresolved uncertainty. A later pass never erases an earlier failure.
