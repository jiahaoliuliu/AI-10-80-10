# Compose, Views and mixed screens

Trace the journey through visible interactions. Check fixture installation before launch or the triggering event. A stubbed state snapshot can verify rendering but cannot establish that real navigation or data wiring produced it.

Follow robots, matchers and wait helpers to a terminal operation that fails on mismatch. Distinguish a node existing, being displayed, being enabled and actually responding. Check merged semantics, duplicate labels, list recycling, wrong windows and mixed Compose/View roots. Assertions must not repair or trigger the behavior under review.

For negative checks establish a positive settled marker, correct observer and suitable observation window. For repeated taps hold the first request open, attempt the second through the UI and count actual requests. Separate UI idleness from completion of work on another scheduler. Review sleeps, hidden retries and swallowed errors.

A screenshot can establish a reviewed visual state. It cannot alone prove an action, focus order, spoken output or restored navigation.
