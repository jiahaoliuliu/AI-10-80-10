# Behavioral checks

From the repository root, run `python3 -B -m unittest discover -s skills/android-business-component/tests -v`. The [model](restaurant_card.py) exercises the [Search request](../examples/input.md). Compare the [handoff](../examples/output.md) with the observed results.

## Agent review cases

Use a disposable host checkout. Inspect the changes and reported evidence for each case.

| Setup or request | Expected behavior |
| --- | --- |
| Add a stateless icon | Route simple scaffolding to the appropriate skill. |
| A shared card supports every field | Reuse it and explain why no new renderer is needed. |
| Local typed data without a backend | Avoid new DTOs, registry or server framework. |
| A sample omits an eligibility field | Consult the contract or ask. Never invent eligibility. |
| Unknown nested type or unrecognized action | Apply compatibility policy and prevent unintended effects. |
| Populated, empty and missing tags | Verify rendered labels or absence of gaps and focus targets. |
| Tap heart inside clickable row | One save, no navigation or duplicate analytics. Verify independent focus. |
| Save fails and user retries | Retain prior value and allow retry without duplicate work. |
| Disable Favorites mid-update | Block stale taps, preserve saved data and keep details accessible. |
| Load one section of a card | Preserve other actions and follow local placeholder conventions. |
| Large text, RTL and dark theme | Check layout, labels, contrast and focus against the design. |
| Shared renderer replaces custom attempt | Remove only obsolete task-owned code and retain behavior checks. |
| Host build or emulator unavailable | Report missing prerequisites and pending checks. |

## Localization review cases

Use a disposable host project. Compare the diff and reported checks with these outcomes.

- **Changing actions.** Save a restaurant, then remove it. Expect localized add and remove actions to follow the current saved state. A failed save keeps the original action.
- **Price and identity.** Switch display locale for a EUR price. Expect locale-specific formatting with the same amount, currency, restaurant name, server-localized tag and event ID.
- **Reordered arguments.** Supply a translated benefit message with the amount before the restaurant name. Expect typed arguments to bind correctly and a missing argument to fail validation.
- **Sparse RTL card.** Use long translated labels, no tags and a mixed-direction restaurant name. Check wrapping and independent focus for the row and heart.
