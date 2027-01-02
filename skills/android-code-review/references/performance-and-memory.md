# Performance, memory and background work

Identify the user-visible operation, affected thread, lifetime and workload before assigning impact.

- Trace application startup, first render, scrolling and input paths. Look for synchronous disk or network access, database reads, large allocations, excessive decoding, repeated requests, expensive layout or recomposition, blocking waits and lock contention. Explain a possible route to stalled input or an ANR.
- Distinguish a code-path risk from a measured regression. For timing claims compare equivalent builds, devices, data and startup conditions. Ask for existing benchmarks, traces or frame timing evidence. Do not invent thresholds or infer causality from one slow sample.
- Follow ownership from long-lived objects to screens, listeners, bindings, observers, adapters, coroutine jobs and callbacks. Identify the expected release point and any retained reference after it. Check closure of cursors, streams and other resources on exceptions and cancellation. Suggest repeated navigation and a retained-object trace when inconclusive.
- Inspect WorkManager scheduling, unique work identity, constraints, retry/backoff, cancellation, process restart and duplicate enqueue paths. Review foreground service lifetime, start conditions and user-visible notification behavior for affected versions. Check interaction between scheduled work and foreground retries.
- Consider unnecessary wakeups, frequent polling, battery use and stale work after logout. Request evidence of the actual schedule before claiming battery impact.

When both foreground and scheduled paths retry, trace which path owns the queue item as connectivity returns. Compare unique work names, constraints, backoff limits, cancellation on logout and recovery after process restart. Ask for scheduler history and wakeup counts alongside network attempts and durable effects. Multiple callbacks alone cannot quantify energy use.
