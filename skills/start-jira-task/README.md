# Start or resume a Jira task

Use `start-jira-task` after agreeing on a ticket and before planning the implementation. It prepares a Git workspace, checks Jira ownership and status, and optionally records the task in a daily note. It stops before editing application code.

## Get started

Copy the whole directory into your agent's skills directory. Select `start-jira-task` or invoke `$start-jira-task` in Codex from a Git checkout. Replace the sample key with your own.

> Start DEMO-42 in a separate worktree. Show me the proposed Jira changes before applying them.

Provide the repository if you have several open. If the project uses a different integration branch from the remote default, name it explicitly. New work needs a reachable Git remote and a known base.

## Choose a workspace

- **Separate worktree (default).** Keep the current checkout intact. A new task gets its own sibling directory and branch.
- **Traditional branch.** Ask to switch in the current checkout. Save your changes first. The agent stops before switching a dirty checkout.
- **Resume.** Give the same ticket key again. The agent searches existing branches and worktrees even if the title changed. Specify the branch if several match.

The default branch pattern is `<KEY>/<title-slug>`. A new branch starts at the selected base. A branch recovered from a remote ticket branch tracks that ticket branch.

## Decide what the agent may change

Jira access uses an authenticated CLI first, then MCP or an authorized API. Review the missing label, assignment and workflow transition before granting permission. No credentials belong in the prompt. With Jira offline, supply a confirmed key and summary for local setup and verify the remaining fields manually.

Journaling is off by default. To enable it, specify Logseq, Obsidian or plain Markdown and a configured directory. For example, “Record this task in my configured Obsidian daily notes using UTC.” The skill matches today's entries by issue key. A repeat on the same day should leave an active entry unchanged.

## Check the result

Look for the selected directory, branch and base, plus a separate result for each requested update. If a session ends halfway through, run the same request again. Check what remains blocked before moving to planning.

[Sample input](examples/input.md) · [Expected output](examples/output.md) · [Behavioral tests](tests/scenarios.md) · [Agent instructions](SKILL.md)
