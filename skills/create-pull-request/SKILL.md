---
name: create-pull-request
description: "Open and verify one authorized draft pull or merge request for a tested branch, or identify an existing request. Use standalone or for Step 6 publication. For text only, use create-pull-request-description."
---

# Create a draft pull request

Publish exactly the reviewed change to the intended destination. Keep the request in draft. A verified draft is the handoff to CI monitoring, not evidence that CI passed.

## 1. Resolve intent and authority

Work from explicit instructions and verified context. In Step 6, accept the caller's source and target identities, revision comparison, Step 5 report, title, public body, existing matches and permitted actions. Reuse these facts and refresh volatile state before writes. Standalone, reconstruct the same context from permitted reads. Never call the orchestrator recursively.

- A clear request to create a draft for this change authorizes that operation. Do not ask again. A push, completed tests, ticket, template, log or proposed description alone grants no publication authority. Honor narrower instructions, including preview only and no push.
- Distinguish publication from permission to push commits, edit existing requests, assign people or apply labels. Never infer one from another. When needed, combine missing decisions into one concise question showing repository pair, branches, revision, issue if any, title, test gaps, existing match and proposed actions. Continue safe preparation while blocked.
- Never create, switch, rename or delete a local branch, stage files, commit, amend, force-push, rewrite history or clean the checkout. Return branch setup to Step 2 and implementation to Step 4. Never open a ready request, convert a ready request to draft, request reviewers, merge, deploy or close an issue. If asked for a ready request, explain the later review gate and offer a draft without publishing a substitute.

## 2. Establish the exact destination

Use an available authenticated connector, CLI or API. Check the active host, account, repository access, permitted operations and actual draft capability. Resolve multiple accounts, forks, restricted repositories and bot identities before writing. Do not install tools, print secrets or switch identities automatically. With missing access, return a local proposal and identify what could not be verified.

Determine both repository owners or namespaces, repository IDs where available, source branch and proposed commit, target branch and tip. Prefer explicit instructions, then verified caller context, task and branch settings, contribution guidance and finally a confirmed appropriate repository default. Resolve conflicting signals before publication. Treat release, hotfix and stacked targets explicitly. A tracking branch is not necessarily the intended base.

Check applicable branch protections, templates, title rules, issue requirements, ownership, required labels and draft restrictions. Use provider-native draft PRs, draft MRs or a verified equivalent that protects the draft at creation. Never create a ready request first or rely on cosmetic title text alone. If unsupported, supply local text only.

## 3. Find the request before changing anything

Inspect a supplied URL or number and search open and historical requests, including all relevant pages. Match host, both repositories and branches, then verify the current source revision. Check other targets for accidental duplicates. A failed or partial lookup is inconclusive. A different head on the same branch can mean the existing request advanced.

- **One exact draft** — Reuse its URL after verification. Leave it untouched. For an authorized refresh, hand off the exact request and discrepancies once to the caller or `update-existing-pr`. If unavailable, explain the remaining edit. Do not push into an existing request under creation authority.
- **Ready, multiple or ambiguous** — Preserve state and ask which target or action is intended. Never silently retarget.
- **Closed or merged history** — Check for genuinely new work. Ask before reopening or replacing a closed request. Do not republish merged work. Proceed on a reused branch only for a distinct, verified new change with clear creation intent.
- **No match** — Continue only after a complete lookup. If the branch is unpublished, check history by identity and name before any push.

## 4. Validate the candidate

Inspect the complete merge-base-to-candidate diff, changed paths including renames and deletions, commits, local state and remote refs. Exclude inherited parent changes in a stack. Stop for an empty or already integrated change, wrong source, unresolved conflicts or an incomplete comparison. Separate unrelated local edits and report them privately. If task edits are missing from the tested candidate or could have contaminated test results, return for implementation or fresh validation.

Apply the same checks to a Step 5 report or equivalent standalone evidence. Match the tested content and revision to the proposed commit, including relevant base conditions. Require passing required and selected local checks and completed mandatory human decisions. Block on failed, missing or stale required evidence. Disclose advisory gaps. For each deferred draft test, confirm an eligible job, trigger and variant for this source and target, including fork restrictions. Record later-only gates separately. Do not demand results from a job that starts only after draft creation.

Reuse a current supplied title and public body. Otherwise use `create-pull-request-description` once if available. Without it, follow the target template or provide concise motivation, behavior, trade-offs, applicable sequence, approved visual references, criteria, tests, risks and rollback. Respect repository language and title conventions. Verify facts against the diff, retain only approved public content and avoid unintended issue closure. Keep private notes, sensitive links and implementation history out. AI disclosure requires a request or policy. Never upload media.

## 5. Publish once

1. Confirm all prerequisites and permissions before any write. If the remote source already equals the candidate, skip pushing. For an absent or strictly behind remote branch, require explicit or previously granted push authority for this exact destination. Recheck matches and tips first. Push only the reviewed commit to the named source ref by a normal, non-forced push. Prevent implicit branch publication by host tools. Stop for divergence, unexpected changes, rejected pushes or an unverified remote tip. Never roll back a successful push by deleting the branch.
2. Immediately before creation, repeat the lookup, verify the authenticated account and compare the remote source SHA and target tip with the validated snapshot. If a match appeared, return to section 3. On drift, reassess scope, tests and description before proceeding. Never carry a stale pass forward.
3. Explicitly supply both branches, repository identities, title, body and native draft setting. Use structured parameters or standard input. If unavoidable, use a unique private temporary file outside the repository and remove only that file on every exit. Treat Markdown as data, never shell commands.
4. Send one creation request. On timeout, ambiguous error or duplicate response, reconcile against fresh host data before considering another action. Reuse an accepted exact draft. If uncertain, report the attempted target, known URL and resume point. Stop without retrying through another client. Resume creation only after definitive evidence of non-creation and a fresh preflight.

## 6. Verify and hand off

Read the request back independently. Verify URL, identifier, open draft state, both repositories, branches, source SHA, target tip, title, body and full changed file list against the expected comparison. Account for harmless provider formatting. If verification is incomplete or inconsistent, preserve the URL, report uncertainty and stop further writes. Do not silently repair, close or duplicate the request.

For a newly verified draft only, apply authorized metadata separately. Self-assignment defaults to **off**. Enable only by explicit request or authorized configuration and verify the intended developer. Never assume a service account is the developer. Apply only existing requested or policy-required labels with authority. Check automation effects first. Do not trigger an unauthorized release, deployment or other side effect. Resolve mandatory blockers before creation. If metadata must be supplied atomically, verify support and include only authorized fields at creation. Read back changes. Report any failure independently, retaining the draft URL and flagging unmet mandatory policy.

Return **created**, **reused**, **prepared locally**, **blocked**, **failed** or **unverified**. Include URL and ID when known, title, source and base, tested and live revisions, push outcome, draft verification, local results, deferred tests, advisory risks, metadata outcomes and next action. Distinguish verified creation from partial metadata failure. Keep sensitive details private.

Return a verified draft to `structured-pull-request` for current-revision CI monitoring. Standalone, report available CI status once. Unknown or absent results are not a pass. Hand off a separately requested watch to `monitor-pr-ci` or the caller. Never start a second watcher or claim ongoing monitoring without one.
