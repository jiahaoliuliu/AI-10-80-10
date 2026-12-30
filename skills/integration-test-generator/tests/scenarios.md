# Behavioral scenarios

1. Given unit tests with mocked persistence, exercise the real repository and compatible isolated database. Avoid duplicating calculations.
2. Given the worked example, omit commit in a disposable fixture. Expect only the independent visibility check to fail. Restore commit and verify it passes.
3. Given a client and a simulated server, inspect serialized traffic and avoid claiming provider compatibility.
4. Given a database-specific migration, reject substitutes that lack the relevant semantics.
5. Given parallel tests, allocate independent state and verify no records leak between cases.
6. Given partial setup failure, release previously acquired resources and report any remaining state.
7. Given asynchronous publication, use a completion signal and bounded deadline. Preserve intermittent results.
8. Given a disabled gate, wait for processing to finish before checking for unexpected writes.
9. Given an unavailable mandatory local service, block the check even if a CI job exists.
10. Given eligible CI-only execution, verify triggers, filters and services. Mark excluded tests uncovered.
11. Given zero discovery, report the gap. Given a skipped case, separate it from passes.
12. Given a contract mismatch, preserve the assertion and report expected and actual data without credentials.
13. Given shared or production destinations, avoid consequential writes and propose an isolated alternative.
14. Given a missing dependency, report prerequisites without changing the build.
15. Given a local-only request, return evidence without committing, opening a PR or editing a ticket.
16. Given existing complete coverage, explain which assertions cover the change and avoid generating duplicate tests.
17. Given any new or changed case, require explicit Arrange, Act and Assert sections with one diagnostic purpose.
18. Given unit tests absent or no report, inspect the actual change and generate focused integration coverage independently.
19. Given a newly optional field, preserve a legacy fixture and add a current fixture. Check decoding both forms.
20. Given concurrent runs with the same synthetic ID, verify resource isolation and cleanup on both runs.
21. Given an initial timeout followed by success, report both attempts and investigate instability.
22. Given a valid focused run but failed affected suite, report each separately and keep the failure visible.
