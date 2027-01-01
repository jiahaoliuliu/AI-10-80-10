# Description guide

Use the target branch's applicable template and mandatory checklist. Map the following content into its sections. Preserve required headings and order. Otherwise use this fallback in order, with emoji unless conventions discourage it. Drop empty optional sections and all instructional text. Plain Markdown is the portable default.

Use a concise, outcome-oriented title following local issue conventions. Link the issue without triggering automatic closure unless explicitly intended. Use the approved scope for requirements, the plan for rationale, the actual diff for behavior and verified test evidence for outcomes.

For small changes keep context, changes and testing, plus relevant risks or flags. For standard changes add criteria, rationale, reproduction and rollback where useful. For complex or risky work include trade-offs, exclusions, failure modes and three to five review priorities. Scale by risk, not line count. Keep required facts even for tiny changes.

## 🎯 Context

Describe the previous behavior, who is affected, why a change is necessary and the intended outcome. Include the issue link when available.

**General logic** — Explain the rule in plain language. Connect the trigger, decision and outcome, including the important failure path. Keep implementation details for technical decisions.

## 🛠️ What changed

Summarize observable changes and affected boundaries. Do not reproduce commits, file inventories or an implementation history.

## 📸 Visual evidence

Immediately follow What changed when existing approved evidence is relevant. Label what each comparison shows. Preserve valid links and identify outdated material. No invented URLs, local paths, private media or uploads.

## ✅ Acceptance criteria

Use one checklist item per agreed criterion when the format supports it. Check only verified outcomes with matching evidence. Link or name the test. Keep unknown, pending, partial or failed criteria open and explain why. Preserve human decisions and flag discrepancies.

## 🧠 Technical decisions

Explain why the approach fits, what alternative was considered if known, and the important trade-off. Name intentional exclusions when they help prevent scope creep.

### Sequence diagram

Show the changed interaction in the PR. Use a short Mermaid sequenceDiagram with actual participants, messages and the important alternate path. Prefer the template’s diagram slot if present. Show business or system behavior, never a generic diagram of PR creation. On hosts without Mermaid support use a readable text sequence with arrows. If a change has no interaction to illustrate, explain that locally and omit the empty section. Do not invent actors or upload assets.

## 🧪 Testing

### Automated tests

State the tested revision, behavior, runtime, variant and observed result. Distinguish deferred cases from passes. Link stable evidence when available. Keep live CI status in the provider.

### Manual validation

List outstanding human judgments and mandatory status separately. Never invent sign-off.

### How to test

Offer short reproducible steps with safe inputs and expected results, or a sanitized command. This is a reviewer convenience, separate from the human validation plan.

## 🚩 Feature toggles

For introduced or modified flags give Boolean key, default, on/off behavior, dependencies and rollback limits. Keep experiment assignment on the server. Flag any unexplained missing gate for new functionality.

## ⚠️ Risks and rollback

Identify failure modes, mitigation and a practical reversal. Distinguish disabling future behavior from undoing persistent effects.

## 🔍 Review focus

Point to the decisions or interactions most worth inspecting. Omit for routine changes.

## 🤖 AI assistance

Off by default. Include only on explicit request or when required by repository policy. Preserve an existing human disclosure. Describe verified contributions, validation and remaining human responsibilities without inventing tool names or sharing prompts. Example when accurate: “AI drafted the retry logic and regression tests. The author verified the local results. Accessibility feedback is pending.”
