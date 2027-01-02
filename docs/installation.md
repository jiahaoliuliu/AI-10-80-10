# Install skills

Use Python 3.9 or newer from a trusted checkout. On Windows, substitute `py -3` for `python3`. The installer copies files from disk and needs no package manager or network connection.

## Choose skills

```sh
python3 install.py --list
python3 install.py onboard-me loop-me-in --agent codex
python3 install.py --stage first-10 --agent claude-code
python3 install.py --all --agent all --dry-run
```

Choose names, a stage or the whole catalog. Use `first-10` for preparation or `middle-80` for implementation and testing. For Step 5, run `python3 install.py structured-testing --agent codex` and select any combination of the optional generators. For an unattended install with all three, run `python3 install.py structured-testing unit-test-generator integration-test-generator ui-test-generator --agent codex --yes`. For Android, optionally add any combination of `android-unit-test-generator`, `android-integration-test-generator` and `android-ui-test-generator` to that command. Interactive installs offer each companion under its respective generator. All three companions also install independently. After selecting automated coverage, optionally include `manual-test-plan` to assess remaining human checks. To install just the parent and planner, run `python3 install.py structured-testing manual-test-plan --agent codex --yes`. For Android-specific human checks, add `android-manual-test-plan` or install it independently. Use `--markdown` to print the reader catalog with links relative to the repository root.

[The catalog](../catalog.json) controls membership. Unlisted directories are ignored. Experimental entries require `--include-experimental`. Required dependencies appear in the preview. Optional dependencies are offered interactively. During a dry run or unattended install, select optional skills explicitly by name alongside the desired skills. Unsupported agents, missing dependencies and cycles stop installation before any copies are made.

## Step 7 internal review

To choose whether to include the optional Android companion, run the first command interactively. To install both without prompts, use the second.

```sh
python3 install.py structured-review --agent codex
python3 install.py structured-review android-code-review --agent codex --yes
```

You can also install `android-code-review` on its own or select the entire stage with `--stage final-10`.

The local review companion is optional. To install it with the main skill, run `python3 install.py structured-review review-pr-locally --agent codex --yes`. Omit `structured-review` for a standalone installation.

Each reviewer works independently. The interactive installer offers `android-code-review` with `review-code-changes` and `android-test-coverage-review` with `review-test-coverage`. It offers each companion once, even when selected through multiple paths. To install either pair without prompts, use the corresponding command.

```sh
python3 install.py review-code-changes android-code-review --agent codex --yes
python3 install.py review-test-coverage android-test-coverage-review --agent codex --yes
```

The UI reviewers can be selected individually or together. To try both with Step 7, run `python3 install.py structured-review review-ui-changes android-ui-review --agent codex --yes`.

To install the optional ownership reviewer, run `python3 install.py structured-review review-code-ownership --agent codex --yes`. Omit `structured-review` for standalone use.

## Choose a destination

Without an explicit agent, the installer looks for the Codex or Claude executable or configuration directory. If both are detected, choose one or use `--agent all` for both. With no detection, specify a single agent. For unattended runs and previews, specify an agent if detection is ambiguous.

- Codex defaults to `~/.agents/skills`. Existing copies in `~/.codex/skills` are updated there. Setting `CODEX_HOME` selects its `skills` directory for new copies. Two different existing copies of the same skill cause an error.
- Claude Code uses `~/.claude/skills` or the `skills` directory under `CLAUDE_CONFIG_DIR`.
- For project scope, run the script from the target project. The following command writes under the current directory in `.agents/skills`. Claude Code uses `.claude/skills` locally.

```sh
python3 /path/to/AI-10-80-10/install.py grill-me --local --agent codex
```

## Review and recover

The preview lists destinations and file additions, changes and removals. Missing tools produce warnings and fallback suggestions. The installer checks executable availability only. It never authenticates or installs tools.

- `--dry-run` makes no writes and asks no questions.
- Interactive installation asks before replacing modified copies and before applying the plan.
- `--yes` accepts new installations and skips conflicts. Skipping a required dependency blocks its dependents for that agent. Check the summary for skips even on successful exit.
- `--force` authorizes replacement of modified copies. Combine with `--yes` for unattended replacement. Identical file contents are always skipped.

The installer compares file names and contents, ignoring permissions and empty directories. Source dotfiles, Python caches and bytecode are excluded. Avoid symlinks in installation paths and skill trees.

Each replacement moves the original directory into a unique folder under `skill-backups` beside `skills`. Save the printed backup path. To restore, move the current skill folder aside and move the backed-up folder back to its original location. A failed final rename triggers restoration for that skill. Earlier successful installations remain in place.

## Verify the installer

```sh
python3 -B -m unittest discover -s tests -v
```

Tests use temporary home and project directories. They do not start an agent or contact external services.
