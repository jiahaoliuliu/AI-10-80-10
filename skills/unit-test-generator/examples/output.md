# Illustrative results

## Extend and create

The first case belongs in the existing fee suite. The second belongs in the delivery suite. Both are shown together for the executable example.

```python
import unittest
from shipping import shipping_fee, delivery_label


class Fees(unittest.TestCase):
    def test_free_at_threshold(self):
        # Arrange
        subtotal = 100
        # Act
        fee = shipping_fee(subtotal)
        # Assert
        self.assertEqual(fee, 0)


class Delivery(unittest.TestCase):
    def test_label_shows_supplied_fee(self):
        # Arrange
        quote = lambda: 7
        # Act
        label = delivery_label(quote)
        # Assert
        self.assertEqual(label, "Shipping 7")
```

Run `python3 -m unittest test_shipping.Fees.test_free_at_threshold` and then `python3 -m unittest discover`. In the isolated two-case example, the strict comparison returns 5 instead of 0 at 100. Only the fee case fails. With the inclusive comparison both pass. This does not establish that the real provider is wired correctly.

## Update

Under the approved change, 100 and 101 now incur a fee of 5. Check 119, 120 and 121 for fees of 5, 0 and 0 respectively. Preserve meaningful historical cases and leave the delivery test unchanged. Execution pending until the revised implementation is available.

## Blocked

Runner unavailable. No cases executed. Report the missing runner and request an environment with the documented tooling. Leave dependencies unchanged and do not claim a pass.
