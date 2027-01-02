# Localize failures

For a single defect, predict which tests should fail and why. Look for unrelated cases that share a real dependency, a mutable singleton, cached session, persisted fixture, fixed account or order-sensitive teardown. Compare a case running alone, after a failed neighbor and in parallel.

Keep unit failures focused on the responsible behavior. Recommend isolating incidental dependencies while retaining real behavior at the boundary under test. Wider integration failures can be useful when they reveal distinct contract breaks. Do not optimize for the fewest failures by deleting meaningful checks.
