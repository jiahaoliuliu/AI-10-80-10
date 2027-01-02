# Compose behavior

Trace mapped inputs through the composable tree. Check which conditional owns the complete visual slot, including padding, spacer, icon, semantics and action. Compare missing, empty and unknown payloads after a previously populated state.

Read modifier order from the actual chain. Trace measurement, clipping, drawing, padding, minimum sizes and pointer handling separately. Compare the intended visible and tappable regions. A suspicious order warrants inspecting constraints and actual hit evidence before declaring a dead zone.

Check remembered state against changing item keys and the agreed lifetime. Follow effects through key changes, cancellation and re-entry. Recomposition alone does not establish duplicate navigation or requests. Identify the user-visible outcome and any guard that prevents it.
