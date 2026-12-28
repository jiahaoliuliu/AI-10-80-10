# Illustrative handoff · Product Details

Scope covers one destination, the in-app writer and the notification reader. The Activity forwards decoded inputs to the destination owner. The owner validates before loading and saves only accepted arguments.

- **AC1** Both keys resolve to the same typed ID. New links emit productId. A conflict rejects the delivery. Keep the id reader until old notifications expire.
- **AC2** Omitted campaign stays absent. Omitted tab becomes overview. Explicit nulls, blanks and unsupported tabs fail validation.
- **AC3** Invalid cold input produces a link error and zero loads. A rejected warm update leaves the last accepted product intact. The diagnostic contains a category only.
- **AC4** The owner accepts 22, ignores the delayed response for 11 and rebuilds from the saved fields for 22.

In this example, a scoped search found two deprecated accessor calls before migration and zero after. The legacy key remains intentional. The JVM checks cover decoded fields and simulated restoration.

Pending device checks include opening an older notification, sending a new Intent into the running Activity and recreating the process. Verify the selected product, Back behavior and diagnostic counts. Do not remove the legacy reader until expiry is confirmed and cleanup is approved.
