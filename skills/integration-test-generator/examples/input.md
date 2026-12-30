# Verify commit visibility

An order store exposes save(order_id, total_cents). After save returns, another connection must see the order. The unit tests already verify total calculations. Use a disposable file-backed SQLite database and keep changes local.

The existing Python test fixture provides an initialized database path and a store with its own open connection. It closes the store and removes the isolated directory after each test, including on failure.

## Create a client contract test

A quote client sends a POST to /quotes with an integer quantity. Verify that a quantity of 2 is serialized correctly and a 422 response maps to a validation error. Use the existing local server fixture.

## Update a contract

The approved event now adds an optional currency field. Older events must still load. The broker suite only runs in CI.

## Diagnose an unavailable service

The project requires a local database migration test. Its database is unavailable but a CI job also runs the test. Keep build files unchanged.
