---
name: mvi-viewmodel-refactorer
description: "Refactor existing Android ViewModels, UI consumers and tests toward an agreed Model–View–Intent (MVI) contract. Use for API standardization, typed event migrations, state consolidation, effect handling or incremental migration of multiple ViewModels. Preserve observable behavior throughout."
---

# Refactor Android ViewModels to MVI

Work from the approved task and acceptance criteria supplied by `structured-implementation` or the developer’s standalone request. Preserve what users see, the operations the app performs and the guarantees other consumers rely on. Keep new features and unrelated fixes separate.

## 1. Bound the migration

Identify the target modules, ViewModels, requested contract changes and exclusions. Select the narrowest applicable scope.

- **API standardization** — Rename or align existing entry points. A property rename alone leaves the underlying stream and its delivery policy intact.
- **Partial migration** — Change only the selected inputs, state or effects. Preserve the remaining API.
- **Full migration** — Align the ViewModel, its consumers and tests with the agreed architecture.
- **Batch migration** — Confirm the target set, migrate a representative case first and verify it before applying the pattern in dependency order. Reassess outliers individually.

On resume, compare existing edits and completed checks with the plan. Preserve unrelated work and continue at the first unverified boundary.

## 2. Establish the target contract

Read applicable guidance and compare maintained examples from the same feature or module. Inspect base types, framework contracts, state holders, event handlers, reducers, effect delivery, coroutine ownership and test utilities. Follow explicit developer requirements and local conventions. Resolve conflicts that affect compatibility before editing.

Reuse the project's names and tools. If no target pattern exists, propose a small contract and get agreement first. For example, a project might expose immutable `uiState`, accept typed inputs through `onEvent` and handle navigation in the host. Do not introduce a framework, test dependency or reactive API conversion without approval.

## 3. Trace consumers and dependencies

Map each old symbol to its target, callers, observers, tests and compatibility requirements. Use symbol references and text search, including method references, XML data binding, generated code inputs, Compose screens, Activities, Fragments, coordinators and navigation destinations. Inspect shared ViewModel owners, interfaces, factories, dependency injection, mocks, fixtures and downstream modules.

Check external consumers before removing a public API. If coverage is uncertain, agree on a compatibility strategy. Modify editable sources and regenerate derived files through the project workflow.

## 4. Establish a behavioral baseline

Before changing production code, run focused checks and record existing failures, unavailable prerequisites and gaps. For each important path, capture the starting state, input, visible transitions, operations and outcomes. Include request counts, ordering, cancellation, delivery after collection resumes and recovery from failure where relevant.

Add characterization tests for uncovered behavior at risk. Run them against the original implementation first. Keep expectations independent of private helpers so the same scenarios can be exercised after migration. If observed behavior conflicts with requirements, record the discrepancy and resolve it before changing the affected path.

## 5. Map inputs, state and outcomes

- **Inputs** — Map user actions to existing or new typed events. Preserve arguments and identity. Handle variants exhaustively where possible. Distinguish user actions from internal results. Keep required framework and interface methods. Avoid wrappers that add no meaning.
- **State** — Preserve initial values, refresh indicators, loaded data, pending operations, errors and restoration. Consolidate only related values. Express mutually exclusive states explicitly while allowing legitimate combinations, such as a visible list with one pending save.
- **Outcomes** — Identify who owns navigation, messages and external operations. Record when an outcome may be dropped, replayed or acknowledged, including with absent or multiple collectors. Choose the existing agreed mechanism. Never assume a stream type alone guarantees single delivery.
- **Reducers** — Use a dedicated reducer only when justified by the target design or complexity. Keep transitions deterministic. Perform network calls, persistence and analytics outside state transformations.

## 6. Migrate one buildable increment at a time

Move one behavior or API boundary together with its callers and tests. Where practical, delegate new entry points to existing logic first. Keep one authoritative state owner and one execution path while old and new APIs coexist. Give temporary adapters explicit removal criteria. Avoid changing stream replay, buffering, sharing or collection behavior during a rename.

A behavior-preserving refactor needs no new feature toggle. Preserve existing gates, disabled behavior and rollback paths. Keep localized resources, accessibility descriptions, argument types and locale-aware formatting intact. Separate any new user-facing behavior for planning and feature gating.

## 7. Update consumers and tests

Update input dispatch, state observation, outcome handling, mocks and assertions together. Preserve lifecycle boundaries and owner scope. Avoid starting work from rendering or registering duplicate observers. Keep lifecycle-bound UI objects out of the ViewModel.

Reuse local testing frameworks, dispatchers, fakes and naming conventions. Preserve baseline assertions while adapting calls to the new API. Verify observable results and side-effect counts. Compile the affected target and check changed behavior before continuing. Remove task-owned adapters only after their callers have migrated and compatibility requirements are satisfied.

## 8. Exercise concurrency and recreation

Use controlled dependencies and the project's scheduler to force ordering. Avoid sleep-based tests. Choose cases that apply to the existing policy.

- Start a Favorites load, trigger refresh and finish requests in reverse order. Determine whether the original policy cancels, queues, ignores or supersedes work. Verify which result survives and whether stale errors can overwrite it.
- Tap twice on one item and update two distinct items concurrently. Check deduplication, independent pending flags, failure cleanup and retry counts.
- Cancel work or clear the owner during a request. Verify expected job lifetimes, dispatcher use, exception propagation and absence of unintended late updates.
- Recompose, rotate, recreate a Fragment, stop and restart collection, navigate away and return. Check requests, messages and navigation for unexpected loss or duplication. Include shared owners where applicable.
- Test process recreation separately from rotation. Preserve existing saved-state keys, defaults and restoration behavior, including `SavedStateHandle` when used. Verify that restoration does not repeat completed operations.

## 9. Verify equivalence and classify findings

Compare the same baseline cases before and after each increment. Cover initial load, success, failure, retry, refresh, disabled features and relevant lifecycle and concurrency cases. Check localized output and accessibility where consumers changed. Search for stale references and run the project's applicable builds, downstream compilation, unit and integration tests, UI checks and static analysis.

Fix migration regressions and rerun checks. Pause affected work for existing blockers or incompatible contracts. Report unrelated pre-existing defects separately without silently correcting them. Preserve failing evidence and avoid weakening tests. Distinguish missing infrastructure from a passing result. Claim equivalence only for observed paths.

## 10. Hand off the migration

Report the scope, target conventions, old-to-new API map, affected consumers and modules, characterization tests, commands and observed results. Include measured counts where useful. List differences, blockers, pending checks, temporary adapters with removal conditions, dependency changes and the next safe increment. Identify how to revert a change together with its consumers.

Return evidence to `structured-implementation` for commits, pushes, draft pull requests and journal updates. Standalone use ends with the report.
