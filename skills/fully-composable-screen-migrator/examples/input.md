# Request · Favorites

Replace the production Favorites list with Compose inside its current Fragment. Keep the existing ViewModel, links, resources and XML fallback. Follow the neighboring search screen. Leave the details screen unchanged.

- **AC1** Respect Favorites availability. When available, use Compose only if the independent migration flag is true.
- **AC2** Start one load per destination owner. Recomposition and rotation must preserve scroll and avoid duplicate impressions.
- **AC3** Keep loading, empty, error and content states. Retry once per tap. Open the selected item once and preserve Back behavior.
- **AC4** Keep the route stable during an active visit. Disabling migration must restore XML on the next entry. Revoking access must hide both routes immediately.

Report pending checks if no device is available. Keep cleanup separate.
