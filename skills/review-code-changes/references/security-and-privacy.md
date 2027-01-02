# Security and privacy

Review the protections expected for changed data flows. Trace what each caller may read or change, where authorization is enforced, how external data is validated and which identity scopes storage and caches. Account for existing enforcement layers.

Check whether logs, errors, analytics, debug output or durable records now include unnecessary sensitive fields. Inspect redaction before emission, retention and permission scope. Check whether a failure silently broadens access.

Report the affected data category, path, existing protection and missing safeguard. Omit raw values, credentials, private payloads and unrelated user details. Recommend a focused check with synthetic data. Keep review static and private.
