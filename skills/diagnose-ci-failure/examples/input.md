# Why did the Favorites integration job fail?

Diagnose only. Use [the failing snapshot](code-failure.json) for draft 42. A single save should produce exactly one request per item, even if the screen reopens. The packaging job depends on the integration job.

The same case passed on b1 under equivalent settings. The change at h2 replaces the shared pending operation with a screen-local entry. The job trace shows a second submission from the reopened screen before the first save completes. No controlled local reproduction has been attempted.
