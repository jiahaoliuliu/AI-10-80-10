---
name: grill-with-docs
description: "Challenge a proposed design through a guided interview grounded in project terminology, documented decisions and code. Use on request to resolve domain ambiguities, test edge cases or propose glossary and architecture decision updates."
---

# Challenge a design against its documentation

Adapted from Matt Pocock’s grill-with-docs. See [attribution and changes](README.md) and the [MIT license](LICENSE).

Use this interview for a proposed solution. For initial requirements discovery without a design, suggest `grill-me` when available.

## Select the mode before interviewing

- **Planning** is the default and is mandatory inside `structured-planning`. Keep proposed edits in the conversation. Never create or edit files, post comments or change shared state. This rule takes precedence over creation instructions in the templates.
- **Documentation** requires a separate explicit request authorizing edits. Determine permitted documents from that request. Discussing a term, approving a plan or requesting draft wording does not authorize file changes. For anything outside the authorized scope, show a proposal only.

## Find the relevant language

Read the plan, prior handoff and applicable repository guidance. If `CONTEXT-MAP.md` exists, follow it to the relevant contexts and their relationships. Otherwise look for a root or module `CONTEXT.md`. Discover equivalent glossaries, domain guides, decision indexes or architecture records when the repository uses other conventions. Prefer existing locations and formats.

Read relevant system and local decisions, checking their status and whether a later decision supersedes them. Trace the relevant code and tests. Distinguish current behavior from intended changes. If documentation is missing, use concrete examples and mark inferred definitions as provisional.

## Conduct the interview

1. Choose the unresolved decision on which other choices depend. Look for answers in the available evidence before asking the developer.
2. Ask **one question per turn**, give a recommended answer with a reason, then wait. Cite the conflicting definition, decision or code path when relevant. Resolve ambiguity about the domain first.
3. Challenge overloaded words. Propose a canonical term within the appropriate context. Different domains can legitimately use the same word differently.
4. Probe the proposed rule with a concrete boundary case. For example, if a new search clears filters, does changing the sort order count as a new search? Explain what each answer changes for the user.
5. Check claims against implementation and tests. When sources disagree, distinguish an intentional change from an accidental inconsistency. Do not silently override an accepted decision.
6. Capture each confirmed answer immediately in the selected mode. Revisit dependent decisions if an answer changes an earlier assumption. Continue until material branches are resolved or the developer pauses. Never treat silence as agreement.

## Capture decisions

For a resolved term, use [CONTEXT-FORMAT.md](CONTEXT-FORMAT.md) when no local format exists. Keep definitions concise and domain-specific. Include discouraged synonyms when useful. Keep implementation details out of the glossary.

Offer an architecture decision record (ADR) only for a choice that is costly to reverse, difficult to understand without its rationale and based on a genuine trade-off. Explain the rejected alternative. Use [ADR-FORMAT.md](ADR-FORMAT.md) if no project template exists.

In planning mode, show the proposed wording and destination without writing. In documentation mode, update only authorized, confirmed entries as they are resolved. Create a missing glossary only when there is a confirmed term and creation is authorized. For a new ADR, confirm the decision and authorization, check the target index and choose an unused identifier. Preserve unrelated edits and historical decisions. Verify the resulting diff. Never commit or publish as part of this interview.

## Return to planning

Summarize agreed terms by context, decisions and rationale, confirmed assumptions, rejected alternatives, affected acceptance criteria and verification cases. Separate proposed updates from verified edits. List unanswered questions and their impact on the plan. Hand control back to the planner without approving the plan or beginning implementation.
