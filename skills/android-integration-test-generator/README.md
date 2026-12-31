# Android integration test generator

Use this Step 5 skill when a Kotlin or Java change can fail at the point where real components interact. It works on its own or as the optional Android companion to integration-test-generator. It uses the project’s existing test infrastructure.

Ask it to “Check whether saving a favorite sends the correct HTTP request and preserves cached data after an error. Reuse existing tests and report what ran locally.”

The skill compares existing coverage with the agreed behavior, generates focused Arrange, Act and Assert tests, runs what it can safely execute and reports remaining gaps. It separates local JVM, Robolectric and device results from pending CI checks. It leaves production code and release actions to the coordinating workflow.

## Examples

- [Favorites repository](examples/favorites-repository.md)
- [Database migration](examples/database-migration.md)
- [Background synchronization](examples/background-synchronization.md)

See the [instructions](SKILL.md) and [behavioral scenarios](tests/scenarios.md).
