---
name: feature-toggle-implementer
description: "Gate new features or existing behavior with a server-resolved Boolean toggle. Use for feature rollouts, rollback controls, kill switches and checks for unguarded entry points. Keep experiment assignment on the server. Exclude general remote configuration and experiment creation."
---

# Implement a Boolean feature toggle

Every new feature needs a gate before it becomes reachable. Use one positive Boolean decision per independently releasable behavior. Several screens, components or services can share the same gate. A bug fix that restores agreed behavior or a refactor that preserves it does not by itself need a new key.

## 1. Identify the behavior and its owner

Inherit the approved scope, task IDs and acceptance criteria from `structured-implementation` when available. Otherwise use the developer's request. Identify the current path, the new or controlled behavior, the owning module and what users should experience when disabled. Trace the entry points and side effects before editing. Ask about unresolved business decisions that affect fallback or safety.

## 2. Discover the project's flag mechanism

Read relevant instructions and trace a nearby toggle from declaration through provider, dependency wiring, cache, consumers and tests. Follow local naming, build and registration conventions. Prefer a positive key such as `FAVORITE_RESTAURANTS_ENABLED`. Preserve existing wire keys.

Search declarations and registries for an equivalent gate. Reuse it only if the behavior, audience scope, default and lifetime match. Report conflicting keys or incompatible types before changing their consumers. On retries, preserve existing edits and avoid duplicate declarations, bindings or registrations.

If no provider exists, propose a minimal integration and return the design decision to the developer. Do not silently add an SDK, invent a remote endpoint or ship a permanently hardcoded switch.

## 3. Define one Boolean contract

The provider supplies the final Boolean for the current context. True selects the gated behavior. False selects its defined fallback. The same contract can disable an existing capability during an incident. No separate kill-switch type or inverted second flag is needed.

| Scenario | True | False | Default without a usable value |
| --- | --- | --- | --- |
| New capability | Expose the feature | Keep it unavailable | False |
| Replacement flow | Use the new flow | Retain the previous flow | False |
| Control an existing capability | Continue existing behavior | Use the agreed safe alternative | True when that preserves safe current behavior |

Document the fallback for both explicit false and evaluation failure. If preserving existing behavior would be unsafe, confirm the recovery policy before implementation. Never report success for a disabled operation that did not occur.

Only accept a real Boolean at the application boundary. Treat missing keys, nulls, unknown values, strings and numbers as unavailable. Never coerce them into an enabled decision. Use the project's valid, correctly scoped cache policy if permitted, otherwise use the documented default. An explicit false must override an older true. Do not reuse a decision across accounts or environments. Respect the provider's refresh policy and identify when disabling takes effect.

## 4. Keep experiments on the server

The server owns eligibility, cohort assignment, bucketing, variants and rollout percentages. The application asks its existing provider for the feature key's resolved value. It needs no experiment identifier, variant mapping, percentage calculation, random assignment or cohort membership check. Keep those details out of the feature interface, metadata and client tests. If the integration exposes only raw experiment data, request a resolved Boolean contract before wiring the feature.

Use an authorized read-only registry lookup when available. Report registration as confirmed, missing or unverified. Distinguish registration from the value served to one user. Missing access does not prevent local implementation with a safe default and test doubles. Never create remote keys, change targeting or activate production as part of this skill.

## 5. Integrate the decision

Centralize evaluation in the project's usual feature boundary. Reuse or add only the declarations, generated bindings, build configuration and dependency wiring needed by that pattern. Keep consumers independent of provider details. Resolve the decision consistently within an operation and re-evaluate at the next appropriate boundary when configuration changes.

Check every applicable path, including navigation, deep links, notifications, restored state, API calls, scheduled work, background jobs and feature-specific analytics. Guard the behavior before side effects start. Hiding a button alone is insufficient. Keep the prior path available on rollback. Define safe handling of in-flight work and persisted state without deleting user data or duplicating actions. A feature flag never replaces permissions or server-side authorization.

For example, when Favorites is disabled, omit its entry point, reject or redirect a direct route and avoid starting a favorites sync. Preserve stored favorites for later use. A no-op implementation is appropriate only when silently skipping the operation satisfies its contract.

## 6. Verify behavior and rollback

Use the project's existing automated tests and a fake provider. Map checks to acceptance criteria. Verify observable outcomes, including the absence of unwanted side effects.

- **Enabled** — The intended action is reachable and works. Normal permissions still apply.
- **Disabled** — The previous or fallback path works. Direct entry and background execution cannot bypass the gate.
- **Unavailable** — Exercise missing, malformed and offline responses with and without a valid cache. Confirm the documented default.
- **Context change** — Where applicable, switch users, sign out and restart. Confirm the previous user's decision cannot leak.
- **Rollback** — Start enabled, deliver false and verify the next supported refresh disables access without stale work or data loss. Confirm a later true restores the intended behavior.

Run relevant build, unit, integration and UI checks. Record actual results separately from pending checks. Reserve manual cases for remaining gaps that automation cannot reliably observe.

## 7. Hand off the result

Return a concise PR-ready summary with the key, purpose, owner, related task, default, disabled behavior, protected entry points, registration status, rollback procedure and effective timing, verification evidence and removal condition. Mark unknown details explicitly. For a temporary gate, identify when the old path can be retired and who will remove the code and registry entry. For a retained recovery control, document why it remains useful and when to review it.

Report any unresolved bypass or unsafe fallback as a blocker. Leave commits, pushes, draft PRs and journal updates to `structured-implementation`. Standalone use ends with the same report. Never infer rollout approval from a successful build or an approved implementation plan.
