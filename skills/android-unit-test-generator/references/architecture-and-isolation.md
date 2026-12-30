# Architecture and isolation

Trace responsibility across MVVM, MVI, unidirectional data flow, layered, modular and legacy designs. Follow inputs, outputs and side effects instead of guessing from suffixes. Test each decision where it is owned.

| Owner | Exercise | Keep separate |
|---|---|---|
| Use case or interactor | Eligibility, fallback, error transformation | Repository internals |
| Repository or data source | Source selection, cache policy, error propagation | Independent mapping rules, actual storage and transport |
| Mapper or UI mapper | Real inputs, defaults, unknown values, empty collections and invalid combinations | Library decoding and rendering |
| ViewModel or presenter | Initialization, events, recovery, cancellation and effects | Use case and formatting algorithms |
| Reducer | Prior state plus event yielding the next immutable state | Dispatch, scheduling and effects |
| Validator or formatter | Boundaries, plural choice, date and currency rules | Rendered translations |
| Coordinator or navigation mapper | Routing decisions, required arguments and one-time commands | Actual navigation |
| Worker logic | Retry, success and failure decisions | Platform scheduling and real background work |

Construct DTOs and expected values explicitly. Prefer full value equality when equality represents the contract. Cover custom parsing owned by the application. Leave plain third-party serialization and provider compatibility to the appropriate layer.

For Boolean feature decisions, exercise enabled, disabled, unavailable configuration, rollback and re-enablement when behavior differs. Control the resolved decision in callers. Check prohibited side effects on disabled paths when required. Leave cohort assignment to the server.

Control locale, clock and time zone with explicit inputs. Restore any unavoidable global changes and protect parallel tests. Test resource selection in pure logic where possible. Use an existing suitable Android harness for actual resource resolution. Route layout, truncation and rendered directionality to UI tests.

Parameterize cases sharing one contract when supported. Give each row a diagnostic name or identifiable inputs. Avoid unrelated combinations and shared mutable data. Never make one case depend on the result of another.
