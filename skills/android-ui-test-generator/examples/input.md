# Example requests

## Mixed screen

Cover a Compose confirmation inside a Views screen. The first request starts during activity creation. Use the existing emulator CI job.

## Account permissions

The export menu shows premium export only for premium accounts. Standard and unconfigured accounts must never see it. Use the existing debug runner and an isolated device.

## Failed runner

The runner reports an input injection initialization error before any button is clicked. Diagnose the failure without adding retries.

## CI exclusion

Local execution is optional. The only CI job runs a different product flavor. Can the new cases be marked pending?

## Local recreation

Verify that a premium user can open the export menu after activity recreation. The debug module already supports Robolectric with Espresso. No device run is required.

## Compose and system UI

The Favorites screen uses Compose inside a Views activity. A separate acceptance criterion requires a real OS permission dialog. The JVM harness can render both app controls but cannot exercise the system dialog. Keep all changes local.
