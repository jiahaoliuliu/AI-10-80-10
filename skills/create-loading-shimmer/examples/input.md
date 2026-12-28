# Favorites loading rows

Add loading placeholders to the Favorites list. The existing screen owns navigation, insets and scroll state. Use its restaurant row dimensions, shared shimmer and localized loading status. Keep the existing data requests and saved items unchanged.

- AC1 — On a cold load, show three rows with one shared animation. Hide decorative blocks from accessibility and announce loading once.
- AC2 — Refresh keeps the visible restaurants. A page request appends one placeholder. A pending image affects only its own slot.
- AC3 — Success, empty and error states stop the animation. A failed next page preserves the list and retry restarts only the footer.
- AC4 — Reduced motion keeps the same placeholders static. Leaving the screen stops animation.
- AC5 — Turning off the existing Favorites toggle during loading removes the whole feature, including its loading status.

Compare light and dark themes. Report any checks that need a device.
