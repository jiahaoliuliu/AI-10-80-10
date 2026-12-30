# Illustrative scenario

- **Arrange** an isolated standard account through the existing test service and open the dashboard.
- **Act** by opening the export menu once.
- **Assert** the menu shows the resolved standard access status, then verify the premium export action is absent.

If the status appears before permissions resolve, choose a stronger marker. Verify CI filters and runner availability before marking execution pending. No run is claimed here.

## Loading and confirmation

**Arrange** an isolated export screen and hold the response before the trigger.

**Act** click Export once.

**Assert** wait for visible progress. Release the response once and verify the visible completion status. Release outstanding work on failure before closing the session.

## Stabilization

Use a fresh session and record submissions at the test server. Trigger export once, then wait for the receipt. Verify the exact method, payload and count at completion. Preserve the first failure and report actual retry-free attempts. A single green run cannot establish stability.

## Blocked execution

The authentication job excludes the changed cases. Report a UI coverage gap, identify the missing browser and supply the targeted command. No execution or CI selection is claimed.

The [offline browser suite](../tests/ui.test.cjs) demonstrates the first three examples with synthetic data.
