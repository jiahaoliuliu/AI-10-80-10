---
name: android-navigation-args-migrator
description: "Migrate Android navigation arguments across Activities, Fragments, ViewModels and Compose destinations. Use to retire deprecated accessors, move argument ownership, introduce typed routes or validation, preserve legacy links or migrate multiple screens incrementally."
---

# Migrate Android navigation arguments

## 1. Bound the migration

Start with the approved plan from `structured-implementation` or the standalone request. Accept a destination, file, module, list of screens or search results. If a referenced search is inaccessible, use local search or ask for the relevant matches.

Identify the requested changes to APIs, ownership, types, validation or compatibility. Record exclusions and acceptance criteria. For a batch, list destinations and dependencies. Respect an explicitly narrow fix and disclose remaining risks. On resume, inspect existing edits and continue at the first unverified step.

## 2. Discover the navigation architecture

Read local guidance, maintained examples, build files, graphs and tests. Inspect dependency injection, state owner lifetimes, serialization, argument helpers and deprecation notices. Identify the actual transport at each boundary, including Intent extras, Fragment arguments, XML graphs, Safe Args, Navigation Compose, Navigation 3 and custom routers.

Verify APIs against installed versions. Follow existing patterns. Avoid unapproved dependencies, upgrades and framework changes. Pause affected work if requirements conflict or a new public contract needs approval. Explain the impact and recommend a resolution.

## 3. Trace producers and consumers

Start in the requested scope. Follow each argument from creation through encoding, dispatch, decoding, storage and use. Include navigation actions, Intent builders, other modules, deep links, notifications, widgets and external callbacks. Inspect Activities, Fragments, coordinators, destinations, ViewModels and saved-state readers.

Record keys, aliases, types, defaults and source locations. Check manifest filters and generated API inputs. Edit source definitions instead of generated files. Report callers outside scope and obtain approval before modifying them. Record baseline deprecated-reference counts with the search pattern and scope.

## 4. Classify each argument

Decide from behavior and requirements, even when the current type hides missing values.

- **Required** — Without a valid value, block dependent operations. An empty identifier is no substitute for a missing ID.
- **Optional** — Absence is valid. Define separately how to handle a malformed supplied value.
- **Defaultable** — Apply an intentional product default on omission, such as the overview tab. Apply it to invalid input only when explicitly supported.

Record constraints across fields, such as mutually exclusive identifiers. Resolve ambiguous semantics before changing behavior.

## 5. Capture behavior and compatibility requirements

For each entry point, record representative inputs, expected destination, visible outcome, requests, navigation results and telemetry. Run baseline checks where possible. Separate existing failures from changes introduced by the migration.

Identify published links, older senders, previously delivered notifications, saved back stacks and separately released modules. Determine which formats must remain readable. Record precedence for conflicting keys and whether missing, explicit null and malformed inputs have distinct meanings.

## 6. Define the target contract

Choose one authoritative owner per destination instance. Prefer ViewModel SavedStateHandle for arguments owned by a ViewModel when the owner receives the appropriate defaults. Otherwise follow the established route or host contract. Verify the owner scope, factory and argument delivery path. Share validated values with other consumers.

Prefer typed contracts and small stable identifiers when data can be reloaded safely. Preserve intentional snapshots, offline access and public formats. Avoid sensitive data in URLs and unnecessary saved payloads. Agree on any change to data fetching or access checks first.

## 7. Decode and validate before use

Decode at the appropriate boundary. Handle expected parsing and deserialization failures, including failures before the ViewModel is created. Preserve missing-value information until classification is applied. Validate nulls, blanks, types, identifier formats, ranges, enum values, encoding and combinations. Apply existing authorization checks independently of syntax validation.

Normalize accepted legacy and current inputs into one validated model. Expose required fields as non-null there. Keep optional values explicit. Start dependent requests, mutations and subscriptions only after validation succeeds. Avoid repeated parsing in UI rendering and avoid catching unrelated failures as invalid input.

## 8. Recover predictably

Follow the destination's agreed recovery policy. Depending on the entry point, navigate back, finish a standalone Activity, show an error, redirect, request input or continue without an optional value. Account for an empty back stack and avoid redirect loops. Ask when recovery would change product behavior.

Use existing observability conventions. Where appropriate, record destination, field name, failure category and source category once per rejected delivery. Exclude raw payloads, URLs, tokens, personal data and sensitive identifiers. Prevent duplicate exits and reports on recreation or recomposition.

## 9. Preserve delivery and restoration

Distinguish first launch, view recreation, process restoration, back stack return and a new delivery to an existing owner. Define precedence between restored and incoming values. Keep separate destination instances isolated.

For `onNewIntent()`, preserve existing framework dispatch. Update the Activity's current Intent when required by its contract. Forward a typed payload or parse failure to the owner exactly once. Keep Intent handling in the host. Explicitly persist the latest accepted arguments when required. Do not assume changing the Activity Intent refreshes existing saved state.

For a switch from item A to B, cancel or disregard late A results. Ensure B survives recreation when specified. For rejected B, follow the agreed policy for A without mixing their state. Preserve repeated legitimate visits while avoiding accidental duplicate requests and tracking.

## 10. Migrate incrementally

Start with a representative destination. Make consumers accept supported old and new formats before switching writers. Preserve published routes through compatible readers or adapters. Test mixed versions before removing old accessors. Document each adapter's removal conditions and retain it until those conditions and cleanup approval are satisfied.

Keep each slice buildable. Verify it before repeating the pattern in dependency order. Review exceptional destinations individually. Avoid blanket replacements. Behavior-preserving migrations need no new toggle by default. Follow the parent rollout policy for new features or controlled releases.

## 11. Verify equivalence

Prioritize automated checks against the baseline. Use the project's available tools.

- Unit-test valid, missing, null, blank, malformed, unknown, out-of-range and conflicting inputs. Verify defaults and absence of dependent work on failure.
- Exercise producer-to-reader round trips, old links, encoded characters, notifications and external callbacks. Verify recovery, back stack behavior and sanitized event counts.
- Test cold launch, warm delivery, delayed responses, repeated visits, recomposition, rotation, background return, restored back stacks and process recreation separately.
- Build affected modules and callers. Repeat the original searches and inspect remaining matches, including placeholder defaults. Distinguish intentional compatibility code from unresolved usages.

Report commands, outcomes and unavailable checks. Provide manual steps and expected results only for gaps. Do not infer behavioral equivalence from a zero reference count.

## 12. Report and return control

List inspected, migrated and pending screens, changed contracts and classifications, before and after counts, remaining references, adapters, removal conditions, test results, unverified paths and decisions needed. Limit completion claims to the inspected scope. If nothing remains, report that finding. Never retire, delete or edit this skill during a migration.

Use optional specialists only within approved scope. Choose `fully-composable-screen-migrator` for UI replacement, `mvi-viewmodel-refactorer` for ViewModel contract changes, `android-feature-scaffolder` for new destination structure and `feature-toggle-implementer` for rollout gates. Follow local patterns when unavailable.

Return the report to the developer or `structured-implementation`. Leave commits, pushes, pull requests and journal updates to the caller.
