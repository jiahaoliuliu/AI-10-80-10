# Local storage and upgrades

For Room or SQLite queries, relationships and constraints, seed distinct matching and nonmatching rows. Use an isolated in-memory database only when it preserves the behavior. For atomicity, fail a later operation and inspect the earlier writes after rollback. For committed visibility, read outside the writer transaction through an independent connection.

For durability, use a unique test file, close all handles and reopen it. For migrations, identify supported starting versions and paths from project history. Use the existing migration harness with historical schemas. Seed representative old records, run real migrations, validate the resulting schema and read the values through current code. Check defaults, keys and indices as relevant. A fresh schema or destructive fallback cannot prove preservation. Report missing schemas explicitly.

For DataStore, isolate files and scopes. Stop the previous owner before reopening a file. For SharedPreferences, use a dedicated test namespace and distinguish immediate reads from durability. Never clear application-wide data. Close collectors and handles before deleting only test-owned files. Verify cleanup.

For cache synchronization, seed a known previous value and control the remote response. Observe both the specified local outcome and public result when they form one consistency guarantee.
