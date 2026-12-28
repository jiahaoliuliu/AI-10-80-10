# Example handoff for Search

Compose the existing row, tag group and heart. The host already exposes typed data and handles requests. No new module, serializer or component registry is needed.

- AC1 — The [fixture](../tests/restaurant_card.py) preserves the restaurant identifier and benefit labels. Missing tags produce no tag group. Invalid required data stops mapping.
- AC2 — The row dispatches a details event for the restaurant. The heart dispatches only a save request.
- AC3 — While a change is pending, the heart ignores further taps. On failure it returns to the previous state. A successful retry updates the saved value.
- AC4 — The gate controls only the heart. Disabling it blocks stale actions without changing the saved value or the details action.

This example models presentation behavior in Python. In the Android host, verify focus order, localized labels, tag spacing and the number of requests reaching the API. See the [review cases](../tests/scenarios.md). No device results are implied.
