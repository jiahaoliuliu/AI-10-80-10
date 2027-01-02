# Example input

Review draft 42 using the supplied comparison and thread data only. Do not fetch or run tests. Revision labels here are illustrative.

The host target is T, the verified stacked parent is P and head is H. T is an ancestor of P, which is an ancestor of H. P adds the shared save client. H adds a screen and a test. The screen invokes save on every tap at screen.txt line 18. The client sends each invocation independently. The approved behavior requires ignoring taps until the first response. The only test covers a single tap.

Inline thread 7 and bot comment 9 report duplicate saves. The thread is still open. A local unpublished patch adds the missing guard. CI passed on P alone.
