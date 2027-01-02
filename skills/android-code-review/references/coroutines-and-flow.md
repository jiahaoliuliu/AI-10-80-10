# Coroutines and Flow

For each changed asynchronous operation identify its owner, start trigger, dispatcher, lifetime, cancellation path and observer. Follow the completion path after the initiating screen disappears.

- Compare the scope with the required lifetime. Inspect detached jobs, unnecessary GlobalScope, nested launches that escape the parent, sibling failure policies, and work that should survive a transient observer. Check cleanup on success, failure and cancellation.
- Trace broad catches and runCatching around suspending work. Check whether CancellationException is swallowed, converted into a visible error or followed by retries. Inspect callback cancellation and listener disposal.
- Locate blocking I/O, CPU-heavy transforms or locks on the main thread. Check dispatcher injection or other deterministic scheduling seams against project practice. A suspend modifier alone says little about where blocking work runs.
- Compare cold Flow re-execution per collector with shared upstream work. Inspect lifecycle-aware collection, repeated subscriptions, stateIn/shareIn lifetimes and initial values. For StateFlow check conflation and mutable snapshots. For SharedFlow check replay, buffers, absent subscribers and whether events can be repeated or missed.
- Trace overlapping requests, cancellation of superseded work and stale completion after a newer response. For RxJava or callbacks inspect equivalent subscription ownership, scheduler transitions, disposal and error routing.

Suggest controlled evidence: start A then B, complete B first, cancel or complete A last, and verify state and effects. For a repeated event, identify the necessary collector lifecycle before claiming it was delivered twice.

For cold work and replayed effects, build two timelines. Track subscriptions, upstream starts and cancellations while the response is held. Separately count dialog deliveries before dismissal, after collection resumes, after rotation and after returning to the same owner. Verify that a consumed event stays consumed and a new event still appears once. Do not infer request counts from dialog counts.
