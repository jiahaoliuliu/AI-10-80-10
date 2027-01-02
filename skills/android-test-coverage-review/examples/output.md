# Private Android review of B to H

## #1 — A second save during recreation could go unnoticed

**Major · High confidence · Required R2 · Partial protection · Passed on H**

FavoritesScreenTest.rotate in app debug proves the pending indicator is visible after simulated activity recreation. A second request could leave the same indicator visible. No duplicate was demonstrated.

Extend the existing Robolectric UI case if the fixture observes the real request path.

- **Arrange** an isolated recording endpoint and hold the first response.
- **Act** by tapping Save, waiting for the first request, recreating the activity and releasing the response after checking pending UI.
- **Assert** one request before and after recreation and after completion, with one visible success.

Complete for supplied R2 evidence. No separate process-loss or device claim was requested. No tests were run by this reviewer.
