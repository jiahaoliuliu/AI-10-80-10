# Private review of B to H

## UI-1 — Disabled Favorites still takes title space

Minor · High confidence · Regression · Defective · Sufficient visual evidence

At H the same title truncates in the narrow card. The unconditional trailing slot in card/layout consumes width after the icon disappears. Move the entire optional slot and its spacing behind the condition. Check the original title width with the flag off and the visible action with it on.

Accessibility remains Unknown with Missing evidence. The blank area alone cannot establish an empty focus target. Check traversal and activation separately. No capture or external action performed.
