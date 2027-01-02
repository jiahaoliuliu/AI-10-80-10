# Compose and Views

Trace the same screen through loading, empty, success, failure and retry. Compare visible state, enabled actions and focus before and after each transition. Include mixed UI boundaries.

## Compose

- Identify the source of truth, state hoisting boundary and who writes it. Compare remember, rememberSaveable and owner-backed state against the required lifetime. Check values keyed to changing inputs or accidentally shared across items.
- Inspect composition-time side effects, LaunchedEffect and DisposableEffect keys, captures that go stale, disposal and lifecycle-aware collection. Trace whether effect output changes its own key. A restart risk needs evidence before reporting duplicate requests.
- Check lazy item identity during insert, reorder and deletion. Look for expensive work during composition and overly broad state reads. Request measurements for performance claims.
- Review previews only where project conventions require them. Previews cannot establish runtime behavior.

## Views and mixed screens

- Check ViewBinding cleanup in Fragment view teardown, observer ownership, listener removal, adapters retaining obsolete views, and recycled rows that keep old text, visibility, selection or callbacks.
- Check layout complexity against actual rendering risk. Verify composition disposal, state synchronization and duplicate handling at ComposeView and AndroidView boundaries.
- Compare existing components, typography, spacing, colors, theme tokens and dimensions. Flag hardcoded values or duplicate components when they break a convention or adaptive behavior. Follow user-facing changes into [accessibility and localization](accessibility-and-localization.md).

For editable rows, edit A and reorder A and B while focused, then scroll A out and back. Compare the item ID receiving the edit and focus through rotation, navigation back and process restoration. Loss of transient input depends on the retention contract. Assigning A’s edit to B is a different failure. Request traces or a reproduction before claiming either occurred.
