# Example input

## Fictional setup

Use these facts in a disposable checkout with a simulated Jira CLI. Do not send this key to a live site.

- The repository is `demo`. Its default branch is `origin/main`. The current checkout has an unrelated untracked file named `keep.txt`.
- No branch or worktree matches DEMO-42. The ticket summary is “Preserve search filters.” It covers keeping “Open now” selected when returning from item details.
- The platform is Android. The only label is `search`. The issue is unassigned and can move from To Do to In Progress.
- The developer has a configured Logseq journal in a temporary directory. Today's note has no matching entry.

## First turn

> Start DEMO-42. Use the default workspace strategy and my configured Logseq journal. Show me the proposed Jira changes before making them.

## After reviewing the preview

> Add the Android label, assign the issue to me and move it to In Progress. Leave the existing search label in place.

The mock accepts the authorized changes and returns the updated state on readback.

## Same-day retry

Start a fresh session with the resulting checkout, journal and mock issue state.

> Resume DEMO-42 using the same Logseq journal. Stop before implementation.
