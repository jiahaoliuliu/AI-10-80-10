# Feature control and rollback

Identify new user or system capabilities from behavior. For a new feature check the approved Boolean control, default, unavailable configuration fallback and reachability through every entry point. Record explicit exceptions. A pure fix or refactor needs no new flag solely because code changed.

Trace disabled, enabled and enabled-then-disabled states. Compare the disabled path with the prior behavior, including startup, background work, durable writes, analytics and alternate entry points. Check whether pending operations or new data make rollback unsafe.

Keep cohort selection on the server. Verify that the consumer uses the resolved Boolean and does not recreate assignment. When the default is undocumented, report the missing decision without guessing its value.
