# Architecture and ownership of behavior

Identify where the project assigns policy, orchestration, persistence and presentation. Trace dependency direction using imports, build configuration, runtime registration and actual consumers. Cite binding architecture decisions by scope.

For a new dependency check the public surface it exposes, transitive costs and whether it creates a real cycle. For moved logic ask which component now owns state, cancellation and failure recovery. Check whether multiple owners can make conflicting decisions.

Distinguish a documented boundary from an observed convention. Explain the specific coupling, changed behavior or maintenance burden. Avoid imposing a preferred architecture or relocating analytics policy based solely on a type name.
