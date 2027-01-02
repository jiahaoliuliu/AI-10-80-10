# Accessibility and localization

Use comparable evidence with the same revision, data and toggle states. Select only configurations relevant to the change, such as small and large windows, rotation, dark theme, large font scale, long translations and right-to-left layouts.

- Follow the project's own translation mechanism, whether resources live locally or elsewhere. Check new user-facing text, errors, content descriptions and dynamic state labels. Look for missing keys, fallback behavior, hardcoded strings, concatenation, plurals, positional placeholders and locale-aware formatting.
- Inspect clipping, wrapping, missing actions, truncation and contrast. Compare start/end alignment, directional icons, mixed-direction text and reading order. Change one dimension at a time when isolating a cause.
- Check accessible names, semantic roles, state descriptions, merged semantics, decorative elements, action labels, disabled state and touch targets. Verify focus traversal, keyboard navigation and focus restoration after dialogs or rotation.
- Follow dynamic changes from pending to success or failure. Check whether a person receives understandable feedback without duplicate announcements. A screenshot demonstrates visible state, a semantics test exposes programmatic properties, and neither proves what TalkBack actually spoke.
- Prefer automated assertions where sufficient. For a remaining speech gap propose a short human check with synthetic data. Activate the action using TalkBack, rotate while pending, allow completion and record what was heard, in order. Separate required accessibility criteria from advisory observations according to the agreed policy.

## Verify the action as well as the layout

For clipped controls compare default and enlarged text in both the baseline and affected locale. Check the full label, reachability and neighboring content. Follow keyboard and TalkBack focus from the previous control through activation. Verify the localized name, role, state and completion feedback, and that one activation produces one action. A clipped label alone does not establish a broken click target.

For RTL quantities compare representative plural categories and number formatting with the local translation catalog. Verify start/end alignment and mirroring for directional actions, then compare visual order, semantic traversal, keyboard focus and spoken count and action. Report missing speech evidence independently of visible text.
