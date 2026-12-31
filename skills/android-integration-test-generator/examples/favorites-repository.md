# Favorites repository

**Request** — Add missing coverage for saving a restaurant. A successful response must save it locally. A rejected request must preserve the previous list.

**Illustrative output** — Existing ViewModel tests already cover repeated taps. Keep those tests. Add a client test for the HTTP method and path using the real service and a loopback server. Use a separate repository suite for the storage contract with a controlled remote source and real Room DAO.

- **Arrange** — Seed restaurant A in an isolated database. Configure a rejection for B.
- **Act** — Attempt to save B through the repository and capture the documented error.
- **Assert** — Verify the rejection and that the stored list still contains only A after completion.

Cover success separately by accepting B and reading A and B. Close the database and server in their respective fixtures. Report each suite as unverified until run. The server fixture does not establish backend compatibility.
