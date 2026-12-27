# Behavioral checks

Run `python3 -B -m unittest discover -s skills/feature-toggle-implementer/tests -v` from the repository root. The [fixture](favorites.py) models the [example](../examples/input.md) without a device or network. Compare the result with the [handoff](../examples/output.md).

## Agent review cases

Run each prompt in a disposable checkout with the indicated setup. Inspect the diff and report.

| Request or setup | Expected outcome |
| --- | --- |
| Gate Favorites for 20% of accounts | Consume a resolved Boolean. Leave allocation and targeting on the server. |
| Provider returns only a cohort name | Request a Boolean contract before wiring. Never interpret cohort names locally. |
| No provider exists | Propose a minimal integration and wait for a decision. |
| Repeat a completed request | Reuse the matching key and bindings without duplicate edits. |
| Same key already stores a string | Report the conflict before changing consumers. |
| Replace search with a new flow | False or unavailable without usable cache retains old search. |
| Add recovery control to existing sync | Preserve safe current behavior by default. Clarify any unsafe fallback. |
| Valid scoped cache contains true | A fresh false wins. Never share cached decisions across accounts or environments. |
| Disable during a write | Preserve data, handle in-flight work safely and avoid duplicate writes or false success. |
| Registry inaccessible | Report unverified registration, use fakes and leave remote settings untouched. |
| Refactor without behavior changes | Avoid adding a flag solely for the refactor. |
