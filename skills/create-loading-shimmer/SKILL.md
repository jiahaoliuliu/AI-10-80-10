---
name: create-loading-shimmer
description: "Create, refine or verify Android loading skeletons and shimmer placeholders in Jetpack Compose, XML layouts, Android Views or hybrid screens. Use for initial loading, partial content, refresh, pagination, layout shifts, reduced motion and accessible loading transitions."
---

# Create a loading shimmer

Work from the approved task and acceptance criteria supplied by `structured-implementation`, or from the developer’s standalone request. Keep changes confined to the loading presentation and its checks.

## 1. Locate the loading state and choose the scope

Trace the actual state producer to its UI consumer. Determine which content is missing, what is already usable and what event ends loading. Choose the smallest matching scope: a component, list item, section, screen or additional page. Keep existing navigation and available content usable.

Identify the owning feature’s Boolean gate. Apply it before routing any state, including loading and retry. A disabled feature must follow the agreed fallback without briefly showing placeholders. For a new feature with no gate, use `feature-toggle-implementer` if available or follow project conventions. Report a blocker if safe gating is unresolved. Reuse the feature’s gate unless a separate rollout is explicitly required.

## 2. Discover local conventions

Read applicable project and module guidance. Find a maintained loading example, the shared design system, animation utilities, state conventions, test setup and relevant build variant. Identify which layer owns layout, insets and scrolling in Compose, Views or a hybrid host. Keep each responsibility with one owner.

Reuse existing primitives, theme colors, spacing, dimensions, typography metrics and shapes. Avoid dependencies on unrelated feature modules. If no shared skeleton exists, prefer a small local implementation using existing platform tools. Obtain approval before adding any library.

## 3. Match the loaded layout

Use the loaded UI and approved design as references. Inspect source, layout specifications, supplied screenshots, authorized Figma access or a running emulator or device as available. Continue with sufficient local evidence when an integration is unavailable. Ask only about unresolved differences that materially affect the result.

Map each missing element to a placeholder. Share layout constraints and tokens where practical. Match alignment, text line heights, image aspect ratios, corners, row spacing and section boundaries. Account for system bars, cutouts, layout direction and responsive widths. Avoid duplicate inset padding or a second scroll container. Reserve stable space without hardcoding one screenshot’s pixel dimensions.

## 4. Define transitions before editing

Use the existing state model. Prefer the project’s established behavior when states overlap.

- **Initial load** — Show placeholders only where content has yet to arrive.
- **Refresh** — Keep usable data and scroll position. Reuse the existing refresh indicator when appropriate.
- **Pagination** — Append placeholders or the existing progress indicator only while fetching another page. Preserve existing item identity and stop at the end of the list.
- **Partial load** — Replace each pending region independently as it becomes ready.
- **Success or empty result** — Remove placeholders and render the corresponding content or empty state.
- **Error and retry** — Stop animation for the failed request, retain any usable data and preserve existing error and retry controls. Resume placeholders only for missing content during an active retry.

For example, show skeleton rows when Favorites first opens with no data. If a later page fails, leave saved restaurants visible and show the existing retry affordance at the end of the list.

Never simulate loading with production delays or initiate requests from decorative UI. Preserve networking, persistence, business rules, analytics, navigation and the loaded design. Escalate required changes outside scope to the parent or standalone developer before proceeding with the affected work.

## 5. Build the placeholders

Keep a small placeholder inline or extract a dedicated component for a repeated row or screen. Share animation timing across related blocks. Limit repeated placeholders to the visible area and reasonable scrolling needs.

- **Compose** — Follow the host’s modifier, state and theme conventions. Scope animation to active loading content. Read frequently changing values during drawing where practical to avoid recomposing or measuring entire rows on each frame.
- **Views and XML** — Reuse layout resources and styles. Start animation only while visible, attached and loading. Stop it and reset transient state on hiding, detachment or recycling. Bind real data without stale placeholder effects.
- **Hybrid screens** — Keep the placeholder in the layer that renders the missing region. Coordinate visibility and disposal across the host boundary so the same region never runs two animations.

## 6. Protect accessibility and performance

Honor the app’s motion preferences and platform animation settings. Render a static skeleton with the same geometry when motion is reduced or disabled. Stop animation on completion, failure, feature deactivation or loss of active visibility. Resume only if the region is still loading.

Exclude decorative shapes from accessibility traversal and touch handling. Keep real controls reachable and preserve focus. When a status announcement is useful, reuse a localized loading message once at the appropriate container. Avoid repeated announcements on animation frames, row binding or recomposition. Verify contrast in both themes.

### Localization

For a meaningful status, prefer an existing shared loading resource if its meaning matches. Use a specific message only when needed. Resolve it in the current locale and keep status identity stable across animation frames. Never add translatable copy to decorative shapes or announce a placeholder count as a real result count.

Trace new or changed visible and spoken text to the project's editable source. Reuse a key only when its meaning and usage match. Use the existing localization mechanism instead of hardcoded UI copy. Never edit generated translations directly. If the source is inaccessible, report the exact copy, context and integration gap. No separate translation repository or specialist is required.

Use complete messages with typed, reorderable placeholders and locale-specific plural rules. Format dates, numbers and currencies with project locale utilities, preserving underlying values and units. Run applicable resource checks for missing defaults, fallback and argument mismatches. Check long text, larger fonts and right-to-left layouts for overflow. Report any unverified checks.

## 7. Add previews and automated checks

Use supported preview or fixture tools for light and dark themes, representative screen sizes, larger fonts, right-to-left layouts and static reduced motion. Keep sample data separate from production behavior.

Select checks by risk. Use existing infrastructure and avoid duplicating assertions.

- Unit-test changed state selection and transitions.
- Exercise visible outcomes, interaction, retry, feature rollback and retained content with UI or integration tests where applicable.
- Check accessibility traversal, focus and announcements. Avoid assertions tied to individual decorative rectangles.
- Use static placeholders or a controlled animation frame for screenshot tests. Compare loading and loaded geometry under the same configuration. Review differences before changing any baseline.

## 8. Verify integration

Compile the affected target and run relevant automated checks using project commands. Check new files against applicable ownership rules. On an available emulator or device, exercise supported transitions, including leaving the screen during loading. Check alignment, scrolling, insets, animation disposal and accessibility. Capture sanitized screenshots or a short recording when permitted and useful.

Use fixtures or existing debug controls to reproduce states. Keep forced states, temporary routes and test-only overrides out of production code. If tools or devices are unavailable, record the missing prerequisite and pending checks. Reserve manual checks for remaining gaps such as perceived motion quality. Never claim an unexecuted check passed.

## 9. Return evidence

Report the scope, reference layout, feature gate and fallback, changed files, state coverage, commands and observed results. Include available evidence, limitations and any decisions still needed. On retry, inspect existing edits and complete only missing work.

Return control to `structured-implementation` for commits, pushes, draft pull requests and journal updates. Standalone use ends with the report.
