# Example handoff for Favorites

Discovery owns `FAVORITES_ENABLED`. The app uses one Boolean at the Favorites boundary. Registration is unverified. No remote settings changed.

- AC1 — A true decision enables the button, route and sync.
- AC2 — False removes the button, sends direct links to Home and prevents the sync request.
- AC3 — Default false. No cached value is reused, including after switching accounts. Only Boolean true enables access.
- AC4 — To roll back, have the rollout owner serve false. Foreground entry and the next scheduled job refresh independently. Stored items survive and reappear after true is restored.

The [fixture checks](../tests/test_toggle.py) cover these outcomes with a fake provider. Real device navigation, scheduler integration and server propagation remain unverified. Discovery can remove the guard and registry key after full rollout and the rollback window, once supported clients no longer need the key.
