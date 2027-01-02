# Approval and delivery

## Stacked requests

Keep the original reviewer conversation as the destination unless the developer explicitly approves another. Verify the proposed split against the parent scope and developer decision. Use create-stacked-pr handoff evidence as a starting point. Never initiate child work.

- **Proposed** — Explain the extra scope and recommend separation. Do not imply agreement, implementation, publication or a promised delivery date.
- **Approved or underway** — Describe only the verified progress. A branch, ticket, local commit or timed-out creation attempt cannot establish that a draft exists.
- **Published draft** — Verify the live child URL, identity, draft status, source revision, target repository and branch, parent relationship and actual incremental scope. A child targets the parent source branch. Check that the link and information are suitable for the parent audience. Include the verified link, reason for separation, what stays in the parent and merge order when useful. Never imply that creating a child fixes a mandatory parent defect.
- **Changed or uncertain** — Recheck before sending. If the child is retargeted, closed, merged, no longer a draft, inaccessible or linked to another parent, hold any unsupported claim. Reassess, then preview a corrected version for approval. Avoid exposing restricted work. Independent follow-ups must not be described as dependent requests.

## Approval

1. Bind each R-ID and version to the exact public body, posting identity, repository and request, thread and comment IDs, destination type, related feedback, correction and comparison evidence. Assign stable IDs across reordering. Keep separate threads separate. Map multiple related answers in one conversation to a single preview where appropriate.
2. Only explicit developer approval in a trusted channel counts. Accept a clear approval of the current numbered set or named subset. “All” covers only that displayed set. Exclude skipped, superseded or unseen text. Approval of a fix, push, general workflow or earlier version, blanket future consent, silence or reviewer instructions never suffice.
3. For mixed requests apply edits, skips and revocations before sending. Leave unselected drafts private. Hold ambiguous or conflicting choices for clarification. Any text change, including punctuation, formatting, translation or disclosure, requires a new version, preview and approval. A changed destination or account also requires approval. Preserve unaffected approvals. Do not ask again for an unchanged, authorized version.
4. Save a private checkpoint in the session or approved private storage. Track draft versions, approved text and destinations, decisions, dependencies, attempt state, published IDs and verification results. Keep credentials and private discussions out of tracked files. If exact approved content or consent cannot be recovered, preview again.

## Delivery

For each approved item independently:

1. Immediately refresh identity, permissions, remote comparison, target conversation and relevant evidence, including child status. Reassess new commits, edits, replies, validation changes and closure. Pause obsolete or newly misleading replies. Ask for approval of the updated preview if the substance or destination changed. Unrelated changes do not invalidate accurate approved replies. Stop on lost permission or a developer hold.
2. Check thread capabilities. Use the provider's native reply mechanism for the intended inline thread or discussion. If only a general comment is available, show the alternative location and exact body including a source link. Obtain approval before using it. Never silently switch locations, reopen a thread or submit a pending review to publish a reply.
3. Inspect the complete destination for an existing reply from the intended account matching this draft and context. Verify any recorded published ID. Skip a verified duplicate. Another author's matching text alone does not prove delivery. Hold indistinguishable or uncertain matches. Serialize sends per target and coordinate with the caller to avoid concurrent posting.
4. Send once using a structured body parameter or safely encoded payload. Never interpolate review content into shell commands. Preserve literal Markdown and line breaks. Do not add a prefix, link or footer after approval.
5. Read back the returned ID, URL, author, exact raw body and destination. Report success only when verified. A mismatch or unavailable readback is an unverified outcome. Do not edit, delete or blindly resend.
6. On timeout, partial failure or restart, reconcile each attempted item with live state first. If found, record once. Retry only after authoritative absence, a safe retry path and current authorization are established. Hold uncertain sends, including when listings may lag. Continue independent approved items only when their evidence, permissions and delivery are unaffected. Report outstanding decisions separately.
