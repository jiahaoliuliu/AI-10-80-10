# Validate visual evidence

Map each claim to the least evidence that actually demonstrates it. Source describes implementation, design describes intent, preview shows isolated rendering, runtime captures show a specific state, recordings show an observed sequence and automated tests establish only their assertions. Reports and manual observations need matching setup and results.

For an existing screen default to a baseline and candidate pair. Verify revision provenance against the agreed comparison, including the precise baseline rather than a guessed default branch. For new screens use the approved reference or expected behavior and candidate runtime evidence. If a changed setting is the subject, record it as the deliberate difference.

Inspect both artifacts. Match window and device profile, scale, orientation, theme, locale, font scale, data, flag state, navigation path, settled state and crop. Reject accidental loading frames, overlays, mismatched items and misleading crops for the claim. An intentional loading-state comparison is valid. Separate what can still be established by one image from the unsupported comparison.

When references are inaccessible or return a sign-in page, use only permitted authenticated reads or note the blocker. Never expose private links, personal content or credentials. Flag unsafe material privately and request sanitized replacement. Do not fetch through unauthorized routes or attach anything. Step 5 owns missing captures. Step 6 manages existing PR evidence through manage-pr-visual-evidence.
