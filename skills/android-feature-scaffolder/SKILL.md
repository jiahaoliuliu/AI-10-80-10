---
name: android-feature-scaffolder
description: "Create or resume a new Android feature, Gradle module, screen or reusable UI component. Match the host project's architecture, wire the requested behavior and verify it with automated tests. Use independently or as an optional specialist for structured-implementation. Skip routine fixes, migrations and planning-only requests."
---

# Scaffold an Android feature

Deliver the smallest working addition that satisfies the requested behavior. Follow the target project's conventions. No external template collection or specific Android library is required.

## 1. Establish scope and inputs

When called by `structured-implementation`, inherit the approved plan version, current task ID, acceptance criteria, workspace, exclusions and verification commands. Work only on that increment. Standalone, use the developer's implementation request and supplied acceptance examples. If asked only for a preview, describe the file changes without writing.

Reuse the feature name or infer it from the request. Identify the host, entry point and expected user action. Accept optional storage requirements, API definitions, design references, component names and interaction notes. Resolve questions from the repository first. Ask only when an unknown changes observable behavior, ownership, a public interface or the scope of work.

Choose the narrowest applicable mode. Respect an explicit choice.

| Mode | Deliverable | Boundary |
| --- | --- | --- |
| Component | A reusable composable or View with inputs, events and relevant states | Keep navigation and network access with the caller |
| Screen | A destination, state handling and host integration inside an existing feature | Reuse existing services and module boundaries |
| Feature module | A registered, buildable Gradle module with the requested public surface and consumer wiring | Add a companion API module only when required by the architecture |
| Full feature | An end-to-end user journey across the necessary layers | Reuse modules where possible and omit unnecessary layers |

A new screen alone does not justify a new module. A module request alone does not imply a new backend or database.

## 2. Discover the architecture

Read applicable instructions, module guides, ownership rules, Gradle settings, convention plugins, version catalogs, source sets and CI checks. Trace a comparable feature from its host through UI, state, business logic, data, bindings and tests. Prefer a maintained example in the same module or product area. Identify the reference paths and explain which patterns apply.

Determine the actual architecture and technologies from evidence. Examples include MVVM or MVI, Compose or XML, Hilt or manual injection, Retrofit or Ktor, Room or DataStore. Follow hybrid boundaries where they already exist. Avoid introducing a framework, plugin or dependency outside the approved design.

Use applicable local generators or templates after checking their output scope. Otherwise derive the structure from the neighboring implementation. Reuse conventions without copying business rules, identifiers, private links or credentials. If no comparable feature exists, follow documented project defaults and surface consequential uncertainty.

## 3. Map files and resume safely

Derive module paths, namespaces, class names, route identifiers, resource prefixes and test locations from local examples. Check for collisions across source sets and existing registrations. Verify the workspace and inspect local changes before writing.

Classify each intended file or registration as missing, already correct, partially implemented or conflicting. Preserve existing behavior and unrelated edits. Complete only missing work. If edits overlap ambiguously, pause that portion and describe the conflict. Never replace a directory to regenerate it. On retry, verify existing bindings, routes and module includes before adding anything. A complete repeat should produce no diff.

## 4. Implement only the required data and business behavior

For each endpoint, use the applicable version of an OpenAPI or Swagger specification, an existing client interface, backend documentation, an authorized integration or supplied request and response examples. Prefer the agreed contract. Flag contradictions with examples or deployed clients rather than guessing.

- Map method, path variables, query fields, headers, body, response variants and errors. Keep operation names distinct for multiple endpoints. Reuse authentication and transport configuration.
- Preserve wire names, required versus optional fields, nullability, numeric precision, nested objects, collections and unknown enum handling. A sample alone cannot prove that a field is mandatory, nullable or exhaustive.
- Generate request and response types, serializers and mappers only where needed. Keep transport, domain and display models separate when the project does. Map only fields required by the use case.
- Preserve meaningful absence. A missing price must never silently become zero. Use documented fallback behavior or surface the missing decision. If a contract is incomplete, continue independent work and keep unresolved operations visibly blocked. Never invent a production endpoint or return fake success.
- Implement repositories, use cases and local storage only when justified. For persistence, check existing schema, migration policy, cache lifetime and source of truth. Escalate an unplanned migration before changing stored data.

## 5. Build the UI from available evidence

Use authorized Figma context when available, or supplied screenshots, written requirements, design documentation and neighboring screens. Record which details are inferred. If a design cannot be accessed, proceed with confirmed behavior and identify what still needs visual verification. Never claim a visual match without inspection.

Reuse design-system components, theme tokens, localized resources and accessibility patterns. Model the relevant content, loading, empty, error and retry states. Follow the project's lifecycle, cancellation and state restoration patterns. Keep event handling with the appropriate owner. For a component, expose only the inputs and callbacks its consumers require.

### Localization

Follow the host's resource ownership for screen titles, navigation, empty states, errors and accessibility labels. Resolve text in the current locale at the UI boundary in Compose or Views. Keep a reusable control’s label supplied by its host where that is the existing contract. Avoid retaining resolved text across locale changes. Keep route names and test tags stable.

Trace new or changed visible and spoken text to the project's editable source. Reuse a key only when its meaning and usage match. Use the existing localization mechanism instead of hardcoded UI copy. Never edit generated translations directly. If the source is inaccessible, report the exact copy, context and integration gap. No separate translation repository or specialist is required.

Use complete messages with typed, reorderable placeholders and locale-specific plural rules. Format dates, numbers and currencies with project locale utilities, preserving underlying values and units. Run applicable resource checks for missing defaults, fallback and argument mismatches. Check long text, larger fonts and right-to-left layouts for overflow. Report any unverified checks.

## 6. Wire the host

Apply the approved integration changes directly. For modules, register the Gradle include, namespace, plugins, source sets and consumer dependencies using existing build conventions. Check dependency direction and avoid cycles. Add manifest entries only when needed. Respect product variants.

Connect the required dependency bindings, factories, navigation arguments, entry point, Back behavior, resources and host calls. Verify the public surface is reachable from its intended consumer. For a component without a requested production consumer, demonstrate it through a suitable test host or preview instead of inventing a route.

## 7. Verify the increment

Map each acceptance criterion to an observable assertion. Prefer existing test tooling and deterministic fixtures. Select only levels that cover distinct risks.

- **Unit** — Test decisions, mapper edge cases and state transitions.
- **Integration** — Exercise serialization, repository boundaries, storage or dependency wiring.
- **UI** — Exercise entry, interaction, retry, Back or restoration as applicable.
- **Screenshot** — Cover stable visual states using the project's established baseline process. Do not silently accept new baselines.

Use the project's wrapper and discovered tasks to compile the affected variant and consuming host, run focused tests and check applicable lint or static analysis. Inspect the final diff for missing wiring, duplicate registrations, placeholders and unrelated changes. Avoid empty tests and assertions that cannot fail when behavior breaks.

Record actual commands, results and outstanding checks. An unavailable device leaves an automated test pending for Step 5. Recommend a manual check only for an observable gap that automation cannot reliably cover. Distinguish blocked, implemented but unverified and verified outcomes. Never claim a successful build from source inspection alone.

## 8. Return control

Report the selected mode and reference implementation, task and criterion IDs, created or reused paths, integration changes, automated evidence, remaining risks and next action. Identify any decision that requires a revised plan. Stop at the agreed increment.

Leave staging, commits, pushes, PR creation, progress notes and delivery retries to `structured-implementation`. Standalone use ends with the same report. This skill does not initiate delivery or require the parent skill to be installed.
