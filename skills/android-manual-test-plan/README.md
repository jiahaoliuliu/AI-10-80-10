# Android manual validation

Use this optional Step 5 companion when a person must judge an Android experience. It also works independently. Planning requires no device. For assistance, specify a test target and the operations you authorize.

Preview the installation from the repository root.

```sh
python3 install.py android-manual-test-plan --agent codex --dry-run
```

Omit `--dry-run` to install. Add `manual-test-plan` to install both. Use `claude-code` for Claude Code.

[Instructions](SKILL.md) · [Request](examples/input.md) · [Assessment](examples/output.md) · [Behavioral scenarios](tests/scenarios.md)
