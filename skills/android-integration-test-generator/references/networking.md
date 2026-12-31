# HTTP clients and repositories

Use the project's actual request builder, Retrofit or equivalent service, OkHttp configuration, converters and relevant interceptors. Route all traffic, including authentication and redirects, to controlled endpoints. Verify destinations before sending anything. Use synthetic headers and tokens. Never relax the application's network security policy to get a test running.

Use the project's version of MockWebServer or another loopback fixture on an allocated port. Bind before creating the client. Supply an explicit response per expected attempt and fail unexpected calls promptly. Inspect captured method, encoded path, relevant headers and semantic body using independently authored expectations. Bound request collection and shut down the server even after setup fails.

Select relevant malformed bodies, status codes, timeouts or retry limits. Verify idempotency at the layer that owns it. A single observed request cannot establish backend deduplication. A fixture proves client handling only. Use separate provider contract evidence for server compatibility.
