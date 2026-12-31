# Upgrade an existing database

**Request** — Verify that version 4 adds a non-null archived flag defaulting to false without losing version 3 favorites.

**Illustrative output**

- **Arrange** — Create a temporary version 3 file from the exported schema and insert two distinct favorites.
- **Act** — Apply the registered upgrade to version 4 with the project migration harness.
- **Assert** — Validate the schema and reopen through the current DAO. Both identifiers must survive and both archived flags must be false.

Close handles and remove the temporary database. If the version 3 schema is unavailable, report the blocker and request the historical artifact. Creating a version 4 database directly cannot answer this question.
