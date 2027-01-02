# Attribute stacked changes

Record the official target and source first. A large diff or branch naming convention alone cannot confirm a stack. Use declared dependencies, linked parent requests, commit ancestry and the approved scope.

For target T, verified parent P and child C, compute the official comparison from merge-base(T,C) to C. Separately compute the child comparison from merge-base(P,C) to C. If P is an ancestor of C, the second comparison starts at P. Preserve both inventories and record each finding's owner. Inspect child changes that depend on parent behavior even when the parent introduced the relevant file.

If the parent advanced, was rebased or squash-merged, examine the fork point and equivalent changes. Do not assume the latest parent is the inherited snapshot. If ancestry or ownership remains ambiguous, report the official diff and mark attribution unresolved. Never subtract changes by filename alone. A file may contain both parent and child edits.

On resume verify the parent, target and child tips. A changed target or parent can change scope even with a stable child. Report retargeting as a decision for the caller.
