# Behavioral checks

Run `python3 -B -m unittest discover -s skills/create-loading-shimmer/tests -v` from the repository root. The [fixture](favorites_loading.py) models the [Favorites request](../examples/input.md) and its [expected handoff](../examples/output.md). The tests exercise presentation decisions without an Android runtime.

## Agent review cases

Use a disposable Android checkout with the indicated setup. Inspect the diff, run the relevant host checks and compare the reported evidence.

| Request or setup | Expected outcome |
| --- | --- |
| Add placeholders to an existing Compose list | Reuse the row constraints, shared timing and stable item keys. Verify scrolling across the transition. |
| Bind a recycled XML row to loaded data | Stop its animation, clear the placeholder and display the correct item. |
| Compose content in a Views host that applies insets | Apply insets once. Keep navigation controls reachable and avoid nested scrolling. |
| Load one image in a populated card | Keep all other content interactive. Reserve the loaded image ratio. |
| Refresh, then fail a page request | Keep existing data and position. Retry only the failed region. |
| Turn off Favorites mid-request | Remove placeholders, status and animation. Ignore late results while disabled. |
| Disable animations or leave the screen | Stop active clocks. Resume only when visible, loading and motion is allowed. |
| Inspect with TalkBack | Skip shapes, retain focus and use at most one localized status per loading episode. |
| Compare screenshots | Freeze motion. Compare alignment in light, dark, RTL, large text and narrow layouts. Review baseline changes. |
| Design integration unavailable | Use local layout evidence. Ask only about unresolved decisions. |
| No shared shimmer library | Prefer local platform tools. Seek approval before adding dependencies. |
| No emulator or device | Report pending checks and prerequisites. Never claim visual verification. |
| Repeat the request | Avoid duplicate components, bindings or animations. Leave unrelated edits and Git operations alone. |

## Localization review cases

Use a disposable host project. Compare the diff and reported checks with these outcomes.

- **Shared message.** Supply an existing equivalent loading key. Expect one localized container status, no duplicate key and no labels on placeholder rows.
- **No announcement required.** Add decorative placeholders beside an existing progress indicator. Expect no new strings or second announcement.
- **Motion and locale.** Start a new loading episode in a different locale with motion disabled. Expect the localized message once and no animation. Verify fallback if that translation is missing.
- **Counts and layout.** Render three placeholder rows with a long RTL status. Never announce three results. Check that real controls remain visible and reachable.
