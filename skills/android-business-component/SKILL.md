---
name: android-business-component
description: "Build or adapt an Android component that presents business data and coordinates domain-specific actions, such as a restaurant card, membership summary or delivery selector. Use for contract mapping, state, rendering and interactions in Compose, Views or hybrid screens, including backend-driven UI. Route simple visual controls, screen scaffolding and Gradle module creation to android-feature-scaffolder."
---

# Implement an Android business component

Work from the approved task and acceptance criteria supplied by `structured-implementation` or the developer’s standalone request. Keep the scope to one component and the integration needed by its host. For example, a heart icon with a tap callback is a simple control. A restaurant card combining availability, membership benefits, favorite status and navigation needs business behavior.

## 1. Establish scope and investigate reuse

Identify the host, state owner, supported variants, expected interactions and non-goals. Read local guidance and trace a comparable maintained component end to end. Check how the project handles serialization, state, UI, navigation, dependency injection, component registration and testing. Follow the active architecture during migrations.

Consider these options in order: reuse an existing component, configure it, compose existing pieces, extend a component within its responsibility, then build a custom component. Compare data, behavior, accessibility and design as well as appearance. Record the choice and the specific gap that justifies new code. Avoid dependencies on unrelated features.

## 2. Establish the data contract

Trace data from its authoritative source. For local data, use the existing typed interface. For remote data, consult applicable API specifications, schemas, technical proposals, backend code, existing DTOs, fixtures or authorized integrations. A sample illustrates one case and cannot establish every allowed variant.

Preserve wire names, types, units, precision, stable IDs, required fields, nullability and nested variants. Distinguish absent, null and empty values when their meanings differ. Check how older clients handle new variants. Use the project's compatibility policy for malformed or unknown content. Never infer eligibility, prices or supported actions from appearance. If conflicting evidence changes business behavior, ask for that decision and continue independent work.

## 3. Map data and register the component

Follow the host's existing boundaries. Decode external data at the data boundary, apply business rules in their existing owner, and prepare localized display values and enabled states in the presentation layer. Prefer immutable inputs and explicit events. Avoid adding pass-through models or mappers when existing types suffice.

For backend-driven UI, reuse the existing registry, nested renderers, typed mappers and action handlers. Accept all supported nested variants. Bind new types only where needed and verify resolution through the actual host. For native screens, follow their normal composition and injection patterns. Do not introduce a server-driven framework for one component.

## 4. Render content and preserve accessibility

Use the host’s Compose, XML or hybrid conventions. Compare authorized Figma designs, screenshots or specifications with the design system. Reuse typography, spacing, shapes, icons, colors and controls. Flag material design conflicts for the responsible person. When design access is unavailable, use suitable local references and report what remains unverified.

When optional content is absent, remove its container, gaps, focus targets and hit areas. For example, an empty tag list should leave the restaurant name and rating correctly aligned. Handle missing images and descriptions according to the agreed fallback.

Provide localized labels, correct roles, state descriptions and a logical focus order. Hide decorative icons from accessibility services. Group related text without merging independent actions. Check text scaling, long translations and supported layout directions.

### Localization

Distinguish app-owned copy from already localized server labels, opaque IDs and user content. Preserve their contract. Do not translate restaurant names or parse formatted prices back into numbers. Localize action labels according to the current state and preserve the original currency code. Keep display formatting out of eligibility logic.

Trace new or changed visible and spoken text to the project's editable source. Reuse a key only when its meaning and usage match. Use the existing localization mechanism instead of hardcoded UI copy. Never edit generated translations directly. If the source is inaccessible, report the exact copy, context and integration gap. No separate translation repository or specialist is required.

Use complete messages with typed, reorderable placeholders and locale-specific plural rules. Format dates, numbers and currencies with project locale utilities, preserving underlying values and units. Run applicable resource checks for missing defaults, fallback and argument mismatches. Check long text, larger fonts and right-to-left layouts for overflow. Report any unverified checks.

## 5. Assign each action to one owner

Map each supported trigger to one control, event and handler. Reuse existing navigation, effects and analytics paths. Validate backend actions against supported types and destinations. Disable or omit unsupported actions according to the contract. Keep network calls, persistence and eligibility decisions out of rendering code.

For a restaurant card, tapping the row opens details. Tapping the heart requests a favorite change for that restaurant and must not also open details. If a nested control owns the tap, pass it the action instead of installing another handler on its wrapper. Keep both controls independently accessible. Check that recomposition, recycling and retries do not duplicate events or effects.

## 6. Handle states and feature access

Apply the owning feature’s server-resolved Boolean toggle before exposing new behavior. Reuse a compatible gate across the feature. Use `feature-toggle-implementer` when available or follow project conventions directly. New features default to off without a usable decision. On rollback restore the agreed previous behavior, preserve user data and block gated actions, including stale callbacks. Avoid a separate toggle for each visual element. Report a blocker if the required gate cannot be implemented safely.

Cover states supported by the host and contract:

- **Loading** — Reserve space for missing content. Use `create-loading-shimmer` when available and appropriate, otherwise follow local loading patterns.
- **Success and partial content** — Show valid information. Omit a failed optional section only when the contract permits it.
- **Empty and error** — Distinguish an empty result from unavailable data. Show the agreed fallback and route retry through the existing state owner.
- **Disabled and updating** — Prevent unavailable or duplicate actions while preserving unrelated interactions. Restore the correct state after success or failure.

## 7. Verify observable behavior

Compile the affected target and run focused checks. Choose tests for distinct risks using the project’s existing tools.

- Construct typed fixtures for required, optional, empty, malformed and unknown cases at the appropriate boundary. Check business transformations, formatting and action mapping. Add decoding tests for custom serialization, critical wire contracts or compatibility risks. Avoid testing library behavior alone.
- Exercise state transitions, independent control actions, failure recovery and feature rollback. Assert that each intended interaction produces its expected effect once and disabled actions produce none.
- Verify host registration, dependency resolution and nested rendering through integration checks. Check screen reader traversal, labels, state and focus.
- Use deterministic previews or screenshot tests to compare populated and sparse layouts, themes and larger text. Compare against design evidence when available. Use sanitized fixtures and keep temporary launch overrides out of shipped code.

Record commands, results and missing prerequisites. A preview alone cannot verify action handling. Separate pending device checks from passing tests and reserve manual checks for remaining gaps.

## 8. Clean up and report

Inspect the final diff against the starting workspace. If a shared component replaces a custom attempt, remove only this task’s obsolete models, mappings, renderers, registrations, factories and implementation-specific tests. Preserve existing edits and tests for required behavior. Recheck affected paths after cleanup. On retries, reuse working changes and avoid duplicate registrations.

Report the reuse decision, contract evidence, design discrepancies, changed files, state and action coverage, toggle fallback, test results and outstanding decisions. Return to `structured-implementation` for commits, pushes, draft pull requests and journal updates. Standalone use ends with the report.
