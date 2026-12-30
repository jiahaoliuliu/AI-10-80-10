# Mocking and fixtures

Prefer small deterministic real values, existing builders, fakes, stubs and finally mocks. Keep the subject real. Build data classes explicitly with meaningful IDs, nullable fields and feature decisions. Use fresh mutable fixtures and controlled time. Avoid random expected values and relaxed defaults that hide missing setup.

In a repository test, isolate a mapper that independently owns fallback or formatting decisions. Supply a distinctive mapped result and assert its use. Test the conversion separately with real input and output models. Keep trivial helpers real when they do not introduce unrelated failure paths.

Follow local tools. With MockK use every and verify for regular calls, coEvery and coVerify for suspend calls. With Mockito use the project's typed matchers, captors and Kotlin or Java conventions. Use typed whole-argument matching for overloads. Avoid nesting matchers inside value constructors. Capture generated arguments and assert relevant fields when object equality is unsuitable.

Verify exact counts for contractual effects such as avoiding duplicate charges. Distinguish a forbidden method from a requirement of no interaction with the entire collaborator. A mocked write proves invocation only. Never infer persisted data from it. Avoid locking tests to incidental call order or private helpers.
