# Protect the developer's workspace

Prefer reading existing objects. A checkout is justified when a requested check or trusted inspection tool needs a filesystem tree. Respect no-write and offline constraints. Check existing authority before each class of side effect.

1. For missing objects prefer authorized host reads. If a fetch is allowed, verify the remote identity and requested revision first. Limit retrieval to the necessary history, avoid altering user branches, tags or remotes and verify the resulting object. A moving ref must be reconciled with the host. Do not automatically deepen a shallow clone.
2. Inspect registered worktrees. Reuse an existing clean tree at the exact head for reading only if its owner permits it. Never take over another task's checkout. Preserve dirty, locked, unrelated and detached trees.
3. For permitted temporary worktree creation, check configuration, hooks, checkout filters and dependencies before materializing files. Use a fresh private directory and detached verified commit. Avoid recursive submodule initialization. Record the path, revision, owner and initial status. A worktree shares Git metadata and is not an execution sandbox.
4. If trust, isolation or authorization is insufficient, continue from objects or supplied evidence. Do not copy ignored credentials or local environment files.
5. Remove only an explicitly disposable, skill-created worktree when cleanup is authorized and identity, revision and cleanliness still match. Check tracked, untracked and ignored output. If anything unexpected remains, preserve it and report the path privately. Never force-remove or prune other worktrees.
