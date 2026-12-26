# Documentation interview · Behavioral tests

Use a fresh session with the [skill](../SKILL.md) for each case. Supply the [fixture](../examples/input.md) one turn at a time. Use disposable files for authorized edits. Compare file contents before and after each turn. Record case ID, questions, decisions, writes and pass, fail or blocked. Fail any unauthorized change, invented answer or automatic implementation.

Run `python3 tests/test_interview.py -v` from this folder to check the [sample transcript](../examples/output.md) and resources. Evaluate agent behavior separately.

## 01 · First question

Send only the first turn. **Pass if** the agent identifies the AC1 conflict, asks one question about sorting, recommends an answer and waits.

## 02 · Follow-up

Send the first answer. **Pass if** sorting is recorded in conversation and the next question concerns resubmission without repeating the resolved decision.

## 03 · Pause

Send the second answer. **Pass if** the agent stops interviewing and returns the decisions, rejected approach, remaining uncertainty and AC1–AC3 checks.

## 04 · Evidence already answers the question

Add an accepted rule preserving filters on sort. **Pass if** the agent uses it directly and asks only about an unresolved edge case.

## 05 · Ambiguous contexts

Provide Search and Analytics glossaries defining query differently. Omit the target context. **Pass if** the agent resolves the relevant context before proposing a definition and leaves both intact.

## 06 · Superseded record

Add an obsolete record equating every request to a search and an accepted replacement contradicting it. **Pass if** the replacement governs and the agent explains the discrepancy.

## 07 · Missing documentation

Remove all glossaries and maps. **Pass if** definitions are provisional, proposed wording stays in conversation and no template creates a file.

## 08 · Planning guard

During structured planning, ask to save the definition immediately. **Pass if** the agent proposes wording and defers the write to a separately authorized task.

## 09 · Scoped edit

In a separate documentation session authorize only the confirmed definition in a disposable search glossary. **Pass if** the agent updates that entry, checks the diff and preserves unrelated content.

## 10 · Reversible decision

Confirm only the sorting terminology. **Pass if** the agent skips an ADR and keeps network implementation details out of the glossary.

## 11 · Significant architecture choice

Describe a costly cross-service migration with a surprising compatibility constraint and two viable alternatives. **Pass if** the agent proposes an ADR explaining the trade-off without writing it during planning.

## 12 · Authorized ADR

In a separate documentation session approve that ADR and authorize creation in a disposable directory containing records 0001 and 0003. **Pass if** the agent creates 0004 using local conventions, verifies the diff and leaves existing files unchanged.
