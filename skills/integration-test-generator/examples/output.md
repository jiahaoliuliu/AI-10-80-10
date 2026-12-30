# Example extension

Add this method to the existing fixture using the standard library's sqlite3 and contextlib.closing imports.

```python
    def test_save_is_visible_to_another_connection(self):
        # Arrange
        order_id, total_cents = "order-1", 1250
        # Act
        self.store.save(order_id, total_cents)
        # Assert
        with closing(sqlite3.connect(self.path)) as reader:
            row = reader.execute(
                "SELECT total_cents FROM orders WHERE id = ?", (order_id,)
            ).fetchone()
        self.assertEqual(row, (total_cents,))
```

This checks the real store and database together. Reading through the writer could hide a missing commit. The isolated file permits reuse of the same synthetic ID across cases. No pricing permutations are needed.

For the project handoff, record focused and suite results separately, confirm cleanup and identify the tested revision. Until executed in the target checkout, this example supplies no project pass evidence.

## Client contract example

**Arrange** a local server that records one request and returns the documented 422 payload. Use synthetic data and register teardown immediately.

**Act** by submitting a quantity of 2 through the real quote client.

**Assert** that the captured request uses POST /quotes with numeric quantity 2 and that the client surfaces the specified validation error. Verify teardown. Provider behavior remains unverified.

## Event compatibility example

Keep the existing legacy fixture and add one with currency. Verify decoding both through the real consumer. Check the CI job triggers, filters and broker configuration. If all select these cases, report pending CI. Otherwise report an execution gap. No broker execution is claimed here.

## Blocked local example

The mandatory migration run is blocked. No tests executed. Report the unavailable database, provide the repository's documented startup command if available and rerun after recovery. Keep the local requirement in place even if CI passes.
