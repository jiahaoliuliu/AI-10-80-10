# Example request

Prepare a draft description only for TASK-42 on feature/save-state targeting main. Keep the approved comparison already in the draft. Do not publish, run CI or upload anything.

A slow save used to lose its progress indicator when the screen reopened. A second tap could start another request. The approved fix gives the existing save coordinator ownership of pending state per item. One save per item may run at a time. Reopening observes the same operation. Failed saves leave existing favorites untouched and allow retry. Offline sync is excluded.

The existing favorites_enabled switch defaults to false and still controls access. There is no schema change. The prior approved before/after comparison is in the existing Visual evidence section. Its text is “Before and after — pending indicator on screen reopen.” Keep it verbatim.

The tested revision abc1234 matches the pushed head. The local suite and all required checks passed locally, including duplicate taps, reopening during save and preserving favorites on rejection. A separate narrow-screen layout case is configured for the draft CI job. Spoken feedback is advisory and pending. The host supports Mermaid. No repository template or disclosure requirement applies.
