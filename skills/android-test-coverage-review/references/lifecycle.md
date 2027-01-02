# Lifecycle and restoration

Identify the exact disruption. Recomposition, activity recreation, background return, process loss and cold launch have different surviving state. Inspect what the fixture retains. A retained state holder or singleton can make recreation pass while masking missing durable recovery.

For a pending save, verify one request before recreation, pending UI and request count after recreation, and one final visible result after release. Include stale observers, duplicate events and abandoned callbacks. A final screenshot alone cannot exclude duplicate writes.

For process recovery verify how in-memory state is discarded, what saved or persistent input survives and how the app re-enters. Check an in-flight server commit with lost confirmation when relevant. Scope a saved-state round trip to its actual guarantee. For navigation inspect the back stack, repeated deep links and consumption of one-time events after restoration.
