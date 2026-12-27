# Favorite Restaurants · Component request

The fictional Search module uses Android Views. RestaurantRow owns a CheckBox and receives a localized label, a saved flag, a pending flag and a callback from its host. The neighboring notification toggle binds a label and routes clicks to the host. The host supplies the next state after each request.

> Implement T1 of the approved favorites plan. Add the favorite toggle to the existing row. Keep the existing module, networking and storage. Do not start delivery.

- AC1 — An unsaved restaurant requests saving. A saved restaurant requests removal.
- AC2 — No change is requested while an update is pending, regardless of saved state.
- AC3 — Binding the row renders the localized label and current state. Clicking requests a change without committing a new visible selection before the host responds.
