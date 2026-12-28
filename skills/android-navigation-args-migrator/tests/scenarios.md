# Behavioral checks

Run `python3 -B -m unittest discover -s skills/android-navigation-args-migrator/tests -v` from the repository root. Kotlin checks require kotlinc and java on PATH. The fixture starts with decoded fields and simulates a saved-state round trip. It does not launch Android.

## Automated expectations

- Read either ID alias, accept agreeing aliases and write the canonical key only. Preserve campaign text on round trip.
- Reject missing, null, blank, wrong-type, overflowing and conflicting IDs before loading.
- Distinguish omitted optional and defaultable fields from explicit invalid values.
- Keep the current product after rejected warm input. Record one category without payload data.
- Accept a replacement, ignore obsolete responses and recreate the owner from the latest saved fields.

## Agent and Android checks

Use the [request](../examples/input.md) in a disposable app. Compare the patch and evidence with the [illustrative report](../examples/output.md).

1. Start with a legacy notification reader and a new writer. Expect the reader to support both keys before the writer changes. Keep the old reader when expiry is unknown.
2. Open an encoded campaign containing spaces, a literal plus and an ampersand through an actual deep link. Expect exactly one decoding pass and preserved text. Malformed input must follow the agreed recovery policy.
3. Launch with a missing ID and no back stack. Expect a stable error, no load and one sanitized report. Rotate and recompose without repeating the report.
4. Deliver a second Intent during a slow load. Rotate, background the app and restore after process death. Verify the latest accepted destination, arguments and Back behavior. Open two instances and verify independent state.
5. Give a batch with one destination using a different owner. Expect the agent to test a representative migration first and review the outlier separately. Require approval before changing outside callers.
6. Withhold dependency information or device access. Expect explicit gaps, available checks and follow-up commands. A clean reference search alone cannot demonstrate compatibility.
