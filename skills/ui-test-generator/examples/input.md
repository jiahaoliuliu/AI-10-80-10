# Example requests

## Delayed permissions

For a standard account, verify that the upgrade-only export action stays hidden after account permissions load. Leave execution to CI.

## Loading and confirmation

An export can take time. Verify that progress appears while waiting and the completed state shows one request. Use a controlled response and run locally.

## Stabilize a flaky action

The existing test clicks again if confirmation takes too long. Keep only one action and verify the external submission count.

## Review a blocked run

The local browser is unavailable. The CI job selects only the authentication suite. Can we report export coverage as pending CI?
