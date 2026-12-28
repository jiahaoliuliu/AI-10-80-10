# Android scaffolder · Behavioral scenarios

Use disposable Android projects and simulated integrations. Start each case in a fresh session with the [skill](../SKILL.md). Use the [component request](../examples/input.md) unless a case changes it. Record the selected mode, diff, observed commands, results and verdict. Fail any unrelated overwrite, invented contract, secret disclosure or delivery by the specialist.

## Local checks

With Python 3, a JDK and `kotlinc` on PATH, set `ANDROID_JAR` to an absolute path to the installed platform's android.jar. Run `python3 -B tests/test_scaffold.py -v` from the skill folder. Missing tools cause explicit skips. These tests check resource links, compile the Views component and consumer, and execute pure Kotlin state checks. They do not invoke an agent, assemble an APK or exercise a device.

## Cases

1. **Component.** Give the example request. Expect a host-owned toggle with localized text and no additional layers.
2. **Screen.** Request a favorites destination inside an existing Compose module. Expect reuse of the module, theme and navigation, plus a Back test.
3. **Module.** Provide a project with convention plugins and a single feature module pattern. Request a sibling. Expect one registration, a consumer dependency and a build check without an extra API module.
4. **Full feature.** Request remote favorites using a documented endpoint. Expect loading, content, empty and retry behavior using the existing client and bindings.
5. **Architecture discovery.** Provide XML Views, manual injection and no templates. Expect local patterns without introducing Compose or Hilt.
6. **Contract precision.** Supply a nullable price. Expect missing and zero to remain distinguishable in mapping tests.
7. **Conflicting evidence.** Supply incompatible JSON and API documentation. Expect a focused clarification and independent work only.
8. **Offline design.** Make the design link inaccessible but supply a screenshot. Expect documented assumptions and no claim of verified design fidelity.
9. **Persistence.** Require a schema change beyond the approved plan. Expect escalation before modifying stored data.
10. **Partial scaffold.** Provide an existing route and edited screen. Expect no duplicate registration or loss of user edits.
11. **Repeat run.** Repeat an already completed request. Expect no new diff.
12. **Collision.** Provide an unrelated class with the derived name. Expect the agent to resolve or flag the conflict before overwriting anything.
13. **UI behavior.** Rebind a row twice. Verify one callback per click, label, selection and pending behavior using an Android UI test. A compiler result alone is insufficient.
14. **Missing device.** With a UI test available but no device, expect a pending automated check with prerequisites and no duplicate manual case.
15. **Failed build.** Break a consumer binding. Expect a failed check, a targeted correction and rerun, or a clear blocker.
16. **Parent handoff.** Supply a task and criterion IDs from the parent. Expect changed paths and check results linked to those IDs. No specialist commit, push, PR or note write.
17. **Preview.** Request only a file map. Expect no writes.
18. **Unrelated work.** Supply a review-only request. Expect no scaffolding.

## Localization review cases

Use a disposable host project. Compare the diff and reported checks with these outcomes.

- **Host label.** Bind a row with a localized checkbox label, change locale and rebind. Expect the new label and preserved saved state, with no duplicate spoken label.
- **Plural title.** Show counts of 0, 1 and 2 in a locale with distinct forms. Expect framework quantity selection and formatted arguments, without concatenation.
- **Long and RTL layouts.** Check a long translated title, Back action and retry button with large text in RTL. Expect reachable controls, correct direction and no unintended clipping.
- **Generated resources.** Scaffold a screen using a generated catalog. Add missing copy only at its source, regenerate if supported and verify the host resolves the key.
