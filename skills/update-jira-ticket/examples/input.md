# Example input

## Mock setup

DEMO-42 is an Android bug titled “[Android] Keep filters on Back.” It is In Progress, has the labels Android and search, and has one child, DEMO-43. The current description contains these sections.

- Context — Back clears “Open now.”
- Acceptance criteria — Returning preserves the selected filter.
- Dev notes — Check `SearchModel.refresh()` before changing navigation.

## Request

> Preview a change to DEMO-42 only. Add a criterion that a place which closes during the detail view disappears on return. Leave the child, labels and workflow alone.
