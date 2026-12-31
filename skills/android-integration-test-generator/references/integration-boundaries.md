# Choosing a boundary

Start with the defect the test should catch. A mocked API can verify a decision to call save. It cannot catch a broken HTTP annotation. Exercise the configured client against a controlled endpoint for that risk. A mocked DAO cannot detect a broken SQL predicate. Exercise the DAO against an isolated compatible database.

- Keep reducers, duplicate-tap guards and isolated mappings in unit tests. Route screen recreation, navigation and visible state to UI tests. Reserve human assessment for remaining judgment calls.
- Use a repository plus remote and local sources together only when their coordination matters. For a failed refresh, seed distinct old data, inject the agreed failure and check the specified fallback or rollback. Verify the policy before assuming offline or optimistic behavior.
- For a changed Boolean gate, verify enabled, disabled and missing configuration against the documented default. Check rollback and re-enablement when relevant. Observe unintended writes or requests after completion. Leave assignment to experiment cohorts to the server.
- Reuse evidence when a maintained test already catches the same defect. Add a missing case near its owner. Create a new suite only for an uncovered boundary. Delegate provider-specific SDK journeys to their own harness.
