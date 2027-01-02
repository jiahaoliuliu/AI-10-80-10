# Create a stacked draft PR

A stacked PR lets reviewers inspect additional work that needs code from a still-open parent. Use it when the parent is complete within its original scope and the extra work can be reviewed separately.

Ask “Should feedback C7 be a dependent PR?” for a private assessment. To proceed, approve the child plan and specify which operations are allowed. For example, “I approve plan P2. Create the child branch, implement, test, commit, push and open the proposed draft. Leave the parent unchanged.”

Step 9 can call this helper after a scope decision. It also works independently with Step 6. A separate ticket is optional. Parent review continues under its existing permissions.

See the [instructions](SKILL.md), [recovery and handoff](stack.md), [Favorites example](examples/favorites.md) and [behavioral scenarios](tests/scenarios.md).

After a parent rebase, preserve the original parent boundary and reassess the child-only diff. A child rewrite needs separate authorization.
