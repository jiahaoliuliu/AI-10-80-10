---
name: fully-composable-screen-migrator
description: "Migrate existing Android Views, XML layouts, hybrid screens, Fragment-hosted Compose content or dialogs to Jetpack Compose. Use for incremental UI replacement, removal of redundant hosts or an approved group of connected destinations. Preserve behavior, state, navigation and rollback."
---

# Migrate an Android screen to Compose

## 1. Bound the work

Start with the approved plan from `structured-implementation` or the developer's standalone request. Identify the target, callers, acceptance criteria, exclusions and intended end state. Distinguish replacing the UI from removing its host. Keep redesigns, new features and architecture changes separate. On resume, inspect local edits and prior checks before continuing.

Resolve routine details from the repository. If a contract must change, evidence conflicts or scope expands, pause the affected work. Present the impact, options and recommended checks for approval.

## 2. Discover project conventions

Read local guidance, maintained examples, build files and version catalogs. Identify SDK constraints, Kotlin and Compose tooling, dependency injection, state holders, navigation, design tokens, resources and test commands. Verify APIs and imports against resolved versions using local source or matching official documentation. Avoid unapproved dependencies, upgrades and framework changes. If tooling is missing, report the limitation and provide the exact checks to run later.

## 3. Choose the smallest migration strategy

- **Component** — Replace one reusable view. Preserve its inputs, callbacks and host responsibilities.
- **Screen** — Replace one destination. Keep a required Activity or Fragment as a thin integration layer. Reuse existing Compose content.
- **Simple modal** — Let the parent own visibility and confirmation or cancellation.
- **Rich modal** — Keep a complex sheet in the parent flow when it shares the parent's state. Preserve intermediate steps, gestures and dismissal rules.
- **Independent modal** — Retain a separate destination and scoped state holder when the modal owns its lifecycle, results or work.
- **Navigation cluster** — Migrate connected destinations together only with explicit approval. Map shared state, entry points and exit paths first.

Classify by ownership and lifetime. If ownership is unclear, trace creation, restoration and disposal before choosing.

## 4. Capture the baseline

Record each relevant starting state, user action and expected outcome. Cover loading, content, empty, error, retry, disabled states and feature availability. Trace keyboard, focus, scroll, Back, dismissal, rotation and process recreation. Record requests, results, impressions, tracing and failure reporting.

Run existing checks before edits where possible. Capture comparable screenshots or recordings using fixed data and device settings when available. Identify existing failures and unobserved behavior. Add characterization tests for critical gaps.

## 5. Decide rollout and rollback

- Pure internal cleanup needs no new toggle. For a small visual change or an unreleased feature, reuse an existing Boolean gate only if its fallback and rollout audience fit.
- For a high-impact production screen replacement, complex modal or navigation migration, default to an independent server-resolved Boolean migration toggle. Require approval for an exception. Missing or failed resolution selects the legacy route.
- Preserve any feature availability check. New features require their own availability gate. If unavailable, expose neither implementation. If available, migration OFF selects legacy and ON selects Compose. Never infer experiment cohorts locally.

Choose once at the host or router before creating route-specific state holders, collecting data or emitting events. Never start both implementations. Define when changes take effect, normally on the next entry. Preserve in-flight input and results across recreation. Honor immediate access revocation. Specify how to return to legacy safely, including incompatible saved state. If there is no safe fallback, stop before exposure.

## 6. Separate responsibilities

Reuse the project's entry point or factory for dependencies and arguments. Let the route own lifecycle-aware collection, ViewModel lookup and external effects. Pass immutable display state and explicit callbacks to renderable content. Keep transient UI state near its consumer. Preserve business rules and public contracts.

## 7. Replace the UI incrementally

Work in small buildable slices. For a View host, embed Compose with ComposeView and tie disposal to the correct view lifecycle. For remaining Views inside Compose, use AndroidView or AndroidViewBinding where supported. Document what each bridge preserves and when it can be removed. Check each slice before expanding.

Match typography, spacing, dimensions, edge-to-edge insets, keyboard behavior, animations and dark theme. Preserve focus order, roles, actions and spoken labels. Reuse localized resources by meaning, including plurals, placeholders and locale-aware formatting. Follow the translation workflow, avoid hardcoded copy and leave generated resources untouched. Check long text, large fonts and right-to-left layouts.

## 8. Preserve ownership and lifecycle

Map every existing hook to its purpose, trigger, lifetime and cleanup. Separate once-per-owner work from work repeated on visibility or input changes. Keep requests out of rendering. Use stable effect keys, lifecycle-aware collection and symmetric registration and disposal. Preserve launcher registration, cancellation and one-time result delivery.

Match destination, graph, Activity, shared or modal ViewModel scope. Preserve dependency bindings, factories, typed arguments, assisted inputs and SavedStateHandle where used. Distinguish transient UI state, saveable state and durable data. Check rotation separately from process restoration.

Preserve analytics names, payloads, attribution, impression frequency, loading timings, trace boundaries and crash or error reporting. Verify recomposition and re-entry do not duplicate work.

## 9. Protect navigation contracts

Keep the existing navigation framework unless migration is explicitly approved. Follow local Fragment interoperability, Navigation Compose, Navigation 3 or custom routing patterns. Verify argument defaults, deep links, notifications, external callbacks, Activity and Fragment results, back stack, toolbar and system Back, predictive Back where supported and modal dismissal.

Inspect manifest declarations, intent filters, flags, launch modes and task affinity. Preserve externally significant hosts such as authentication and payment callbacks unless an approved replacement has been verified with its callers.

## 10. Verify equivalence

Compare against the baseline under matching conditions. Prioritize automated checks by risk.

- Build affected variants. Test routing, unavailable features, missing flag values, both implementations, rollback and mid-session changes.
- Exercise UI states and interactions with the relevant View and Compose tests. Check navigation, results, owner lifetime, recreation, restoration and event counts.
- Compare visual and accessibility evidence. For sensitive paths, measure startup or rendering performance against the baseline using existing tooling.

Record commands, results, approved differences and evidence. Investigate regressions before extending the migration. Give manual steps and expected outcomes only for remaining gaps. Never claim device or performance parity without evidence.

## 11. Defer legacy removal

Keep the legacy route functional throughout the rollback window, including independent modals. List cleanup prerequisites and remaining callers. Only after rollout acceptance, closure of the rollback window and explicit cleanup approval, search for direct and indirect references, remove obsolete hosts, layouts, adapters, bindings, bridges and migration gates, then update tests and documentation. Preserve feature availability controls. Rebuild and recheck all entry points.

## 12. Return the migration report

Summarize scope, strategy, files, route selection, ownership, arguments, observable differences, checks and measured results. List pending validation, rollback steps, cleanup conditions and outstanding decisions. Distinguish implementation readiness from rollout and cleanup status.

Use optional specialists when available and in scope. Use `feature-toggle-implementer` for gates, `android-feature-scaffolder` for approved new structure, `android-business-component` for reusable business UI and `create-loading-shimmer` for loading placeholders. Use `mvi-viewmodel-refactorer` only for an explicitly approved contract migration. Otherwise follow local patterns directly.

Return control to the developer or `structured-implementation`. Leave commits, pushes, pull requests and journal updates to the caller. Do not create tickets or change production configuration.
