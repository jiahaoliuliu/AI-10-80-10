# Asynchronous interactions

Control injectable coroutine dispatchers with one test scheduler when supported. Use the existing RxJava test scheduler for controlled streams and restore any global hooks. Virtual time cannot drive unrelated network threads, database executors or device services. Await their actual signals with bounded deadlines.

Subscribe before triggering non-replayed events. Keep a collector active for subscription-driven flows. Distinguish an initial cached emission from the new result. Await the specific expected transition and cancel collectors on every exit. Assert final state when intermediate emissions may legitimately be conflated.

For concurrency, use a barrier to hold the first operation open, observe that it started, issue the second action, then release and await all relevant work. Ensure teardown releases blocked operations even on failure. For cancellation, wait for termination before checking forbidden side effects. Avoid sleeps, unbounded waits and repeated runs until green.
