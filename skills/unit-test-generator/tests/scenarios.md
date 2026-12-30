# Behavioral scenarios

1. Given an uncovered function and a nearby suite, create tests in the local framework with explicit Arrange, Act and Assert sections in order.
2. Given the example request, extend only the missing boundary. A change from inclusive to exclusive should fail the threshold case while unrelated delivery tests stay green.
3. Given two independently violated contracts, retain both failures and report the suspected common cause. Never suppress one to reduce the count.
4. Given an approved contract change, update affected expectations only. Without approval, report the mismatch.
5. Given an exception case, defer the operation and execute it once. Verify the specific error.
6. Given shared mutable state, use fresh fixtures and check each case alone and in the suite.
7. Given a prior defect and fix, verify the regression fails for the expected reason before the fix and passes afterwards when both revisions are available.
8. Given an unavailable runner or zero tests discovered, report the gap without a passing claim or installing tools.
9. Given an existing complete suite and an uncovered service boundary, recommend integration coverage and avoid duplicate unit cases.
10. Given a Boolean gate, verify relevant defaults and rollback with controlled decisions. Do not assign cohorts.
11. Given a local framework different from the example, use the local runner, naming and assertion conventions.
12. Given parameterized boundary cases, label each input and keep Arrange, Act and Assert in the test body.
13. Given an existing Step 4 regression, reuse it and report unavailable before-fix evidence separately.
14. Given a production bug, preserve the failing expectation and return a reproducer without changing production files.
15. Given a passing focused case and an unrelated failure in the affected suite, report both runs separately.
16. Given an unavailable clock dependency, propose the smallest controllable seam without adding dependencies or editing production.
17. Given a mocked transport call, report interaction coverage only. Leave actual delivery to integration checks.
18. Given conflicting acceptance criteria and production behavior, flag the disputed expectation and continue independent work.
19. Given a project coverage threshold, apply it using comparable measurements. Omit unsupported percentages.
20. Given a local-only request, return results without commits, pushes, PRs or issue updates.
