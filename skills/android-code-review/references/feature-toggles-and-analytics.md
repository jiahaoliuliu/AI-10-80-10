# Feature toggles, analytics and observability

## Rollout

- For every new feature verify a server-resolved Boolean decision before the behavior becomes reachable. Match the existing feature-toggle-implementer convention of one positive gate per independently releasable behavior. Reuse an existing gate only when scope, default, lifetime and audience agree. Behavior-preserving refactors and routine repairs alone need no new key.
- Trace enabled and disabled states through screens, deep links, notifications, alternate navigation, workers and side effects. Hiding a button cannot establish that the feature is disabled. Compare default, unavailable configuration, cached state and rollback with the approved behavior.
- Keep experiment assignment and cohort resolution on the server. Identify client-side bucketing or a second local gate that could disagree with the provider. Never invent a default or change remote configuration.
- Review rollback with saved data, queued jobs and older installations. Report unclear requirements for a developer decision.

## Signals

- Map required events to their business trigger and owner. Compare names, properties, timing and failure signals with the project's tracking contract. Do not invent new tracking requirements or assume a provider.
- Trace recomposition, rotation, observer replay, retry and process restoration. Distinguish a user action from a render and a request attempt from a successful outcome. Check event counts at the relevant boundary.
- Verify consent before collection and behavior after withdrawal, including queued events. Follow the [privacy checks](security-and-privacy.md) for payloads and diagnostics.
- Ask whether sanitized evidence distinguishes transport failure, rejection, cancellation and timeout without sensitive data. Missing observability can be an advisory gap even when business behavior passes.

For jobs, compare the decision at scheduling and execution. Cover enabled throughout, disabled throughout and rollback between enqueue and execution. Include a cold start without configuration, stale cache followed by refresh, and account switch with work pending. Verify each path against the approved fallback and queued-data policy. Ask for policy clarification rather than assuming queued data should be deleted.
