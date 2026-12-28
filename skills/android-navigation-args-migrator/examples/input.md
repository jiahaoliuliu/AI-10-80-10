# Request · Product Details

Move the Product Details reader and in-app writer to a typed contract. Keep the Activity and navigation framework. Older notifications still send the legacy key. Use these rules for decoded fields.

- **AC1** Accept a positive decimal productId or legacy id. If both are present they must agree. Write only productId for new links.
- **AC2** Allow an optional campaign string. Default an omitted tab to overview. Accept overview and reviews only. Reject explicit nulls and blank strings.
- **AC3** Reject malformed deliveries before loading. Show a link error on cold launch or retain the current product on warm delivery. Report one failure category per rejection without raw values.
- **AC4** After opening product 11, deliver product 22 through a new Intent. Ignore late responses for 11 and restore the latest accepted arguments after recreation.

Keep the legacy reader until the notification owner confirms that old links have expired.
