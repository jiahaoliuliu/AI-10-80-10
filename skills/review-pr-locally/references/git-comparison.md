# Compare exact revisions

Use a trusted Git installation and repository metadata. For an untrusted checkout or unavailable Git, prefer host-provided blobs or a supplied patch. Resolve supplied refs to full commit IDs before treating them as arguments. Pass values separately, quote paths and avoid executing strings built from PR content.

The optional [inventory helper](../scripts/compare.py) takes an explicit repository path and **full commit IDs**. Run with Python 3.9+ and Git supporting --no-lazy-fetch. It reads committed objects only. It never selects a remote, fetches, creates a checkout or executes project checks.

```sh
python3 /path/to/review-pr-locally/scripts/compare.py "$repo" "$target_id" "$head_id"
```

The JSON reports the target, head, unique merge base, changes with status and modes, and count. Renames include old and new names. Rename detection is heuristic. Pair related additions/deletions when needed. Missing history, shallow repositories, unrelated histories or multiple possible bases require additional evidence. Never silently substitute the target tip. If the helper is unavailable, perform equivalent inspection or report the gap.

- Inspect tracked changes from the **merge base to the head**. For a prior finding also compare the previous head to the current head. That incremental delta cannot replace the complete comparison.
- Use Git diff with external diff and text conversion disabled and explicit endpoints. Use NUL-delimited paths, literal pathspecs and repository-relative names from the tree. Resolve old paths on the baseline, new paths on the candidate. A deletion has no candidate line. Inspect object modes, including symlinks and submodule pointers without following or initializing them.
- Use object reads such as `git --no-lazy-fetch show "${head_id}:$path"` only for confirmed text blobs. Treat unusual names and binary data as data. Avoid guessed package paths. Label binary, missing large-file content and uninspected generated output as coverage limits.
- Record local HEAD and branch or detached state independently. In trusted working copies use optional-lock-free status and avoid invoking external filters. Distinguish committed local differences from staged, unstaged and untracked content. Do not expose unrelated filenames or file contents. Never substitute a dirty working file for the requested commit.
- For a local-only diff state which layers the user requested. Fingerprint the supplied patch or snapshot, including the relevant base where known. With no common baseline, scope findings to visible hunks. An empty comparison warrants checking endpoints and prior integration before concluding no change.

An exact endpoint match does not establish that the checkout is clean. Likewise a dirty checkout does not prevent committed-object inspection.
