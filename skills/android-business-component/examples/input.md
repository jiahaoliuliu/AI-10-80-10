# Favorites on a Search result

Extend the existing Search restaurant card. The host already has a shared row, a tag group, a heart control and a Boolean Favorites gate. Search owns saved state and requests.

The contract requires nonempty string fields `id` and `name`, and a Boolean `saved`. Optional `tags` is a list of strings. Missing, null or empty tags occupy no space. Ignore unsupported actions.

```json
{"id":"r7","name":"Garden Cafe","saved":false,"tags":["Free delivery"]}
```

- AC1 — Preserve identity and tags. Reject invalid required data and omit an empty tag group.
- AC2 — Tapping the row opens details. Tapping the heart requests one change without navigating.
- AC3 — While saving, block repeat saves. A failure keeps the original value and allows retry.
- AC4 — Disabling Favorites hides the heart and blocks stale taps. Keep restaurant details and saved data available.

Check localized labels and independent focus. Keep networking unchanged.
