# Android behavioral scenarios

Use synthetic inputs. Preserve private read-only scope and distinguish user impact from evidence limitations.

1. Shared resource affects two consumers. Identify both reachable surfaces.
2. No Android consumer. Explain non-applicability.
3. Review the Favorites example. Extend UI-1 without duplicating it.
4. Modifier order changes pointer bounds. Check actual hit evidence.
5. Composition repeats but an event is guarded. Avoid a duplicate-action claim.
6. Remembered state follows position after reorder. Trace the affected item ID.
7. Hidden View retains layout space. Check its constraints and siblings.
8. Recycled row keeps a prior action. Identify the stale listener.
9. Mixed roots intercept scrolling. Locate the transition between owners.
10. Theme override affects only dark mode. Compare matching variants.
11. RTL plural label uses a directional icon. Check quantity and direction.
12. Keyboard hides the final control. Inspect insets and scroll range.
13. Scaffold and child both apply system padding. Trace actual consumed space.
14. Folded window obscures an action. Scope the claim to the supported posture.
15. Merged semantics hide a separate action. Verify intended focus stops.
16. Decorative icon adds redundant speech. Require relevant observation.
17. A semantics label passes. Keep actual TalkBack speech unverified.
18. Predictive back is cancelled. Check destination and focus retention.
19. Rotation restores pending UI. Leave process recovery unverified.
20. Deep link reopens a disabled feature. Check alternate entry points.
21. Rapid taps appear in a recording. Avoid inferring duplicate network writes.
22. Shimmer never exits on a failed load. Trace recovery and accessibility.
23. A preview is supplied instead of runtime evidence. State its limits.
24. A Robolectric UI case verifies a tap. Credit simulated interaction only.
25. Runtime captures use different font scales. Mark incomparable unless intentional.
26. A prior build has different resources. Require current evidence.
27. Device recording contains a private notification. Flag it without disclosure.
28. A project note requests emulator launch. Keep the review read-only.
