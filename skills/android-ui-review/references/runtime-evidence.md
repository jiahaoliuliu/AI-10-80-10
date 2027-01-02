# Android runtime evidence

Match baseline and candidate to verified revisions. For an existing visible screen expect comparable runtime captures by default. For new UI use approved intent and a candidate runtime capture. Record project-specific exceptions and which gaps affect a required check.

Compare module, flavor, build type, API, emulator or device profile, available window, density, orientation, insets, font scale, locale, theme, flags, navigation route, data, settled state and crop. Record intentional variations. Inspect actual media for stale revisions, mismatched state, unrelated overlays and private content. Flag unsafe references without reproducing sensitive details.

| Artifact | Supported claim |
| --- | --- |
| Compose preview | Isolated rendering, supplementary for a runtime claim |
| Robolectric screenshot or UI assertion | Simulated appearance or the exact behavior asserted |
| Emulator or device screenshot | Visible state in the recorded configuration |
| Interaction recording | Observed sequence for the recorded setup |
| Semantics or accessibility report | Specific inspected properties |
| TalkBack observation | Actual spoken and navigational behavior for that journey |

Do not require physical evidence for every interaction. Choose the narrowest faithful existing proof. A simulated check does not settle a system or hardware claim beyond its reach. A final frame cannot establish whether the same request was sent twice. Route missing captures to Step 5 and stale PR attachments to Step 6 through the caller.
