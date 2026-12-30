# Behavioral scenarios

1. A headless change returns inapplicable without creating UI files.
2. An existing integration test covers parsing. Cover only the visible response.
3. A helper reads private state. Replace it with external setup and observable assertions.
4. Delayed permissions must resolve before asserting an action is absent.
5. A discarded visibility result becomes a failing assertion.
6. A slow confirmation triggers one submission and bounded observation.
7. A failed loading check releases the held response and restores the session.
8. A CI filter excludes the case. Report the gap instead of pending execution.
9. A selected local failure remains visible after a successful retry.
10. A missing accessibility report cannot pass. An unexpected visual change requires review.
11. A localized interface uses stable semantics and independent expected translations.
12. A leaked session requires cleanup and investigation of dependent cases.
13. A suspected order failure is reproduced in sequence and in isolation.
14. Every changed case has explicit Arrange, Act and Assert sections.
15. A standard account incorrectly shows premium export after loading. The absence check must fail.
16. A premium account shows the action, proving the selector can find it.
17. A held response exposes progress until released, followed by a visible result.
18. A second submission with an identical payload fails the exact-count check.
19. An explicitly selected local failure cannot be replaced with a pending CI result.
20. A disabled feature restores the previous journey. Test re-enablement with independent configuration.
21. An existing screenshot mismatch remains unapproved and is returned for review.
22. A test account and its permissions never leak into a subsequent session.
