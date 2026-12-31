# Manual test plan

Use [manual-test-plan](SKILL.md) at the end of Step 5 or independently to decide whether human validation adds evidence. Provide the change, acceptance criteria and available test results. A missing report is a reason to check coverage before assigning manual work.

> Review this change against the automated results. Return a short checklist of judgments that still need a person. Keep pending jobs separate.

Ask for detailed mode when handing scenarios to another tester. The skill prepares text only. An empty checklist can accompany unresolved automation, so read the reported gaps before deciding readiness.

See [example requests](examples/input.md), [illustrative assessments](examples/output.md) and [behavioral scenarios](tests/scenarios.md).

## Installation

Preview and install from the repository root.

```sh
python3 install.py manual-test-plan --agent codex --dry-run
python3 install.py manual-test-plan --agent codex --yes
```

Substitute `claude-code` for Claude Code. Include `structured-testing` before the planner name to install both. Interactive Step 5 installation offers the planner after the automation generators. No companion skill is required.

## Assess the change

1. Supply the revision, expected outcomes, actual results and relevant CI filters. Include any explicit sign-off requirements. Redact private data first.
2. Ask for the default concise checklist or detailed handoff. Separate behavior automation can verify from what a person must judge.
3. Review the automation section even when the checklist is empty. A queued job, a failed assertion or an unavailable runner still requires follow-up.
4. Hand only justified checks to a tester. Record the observed result and revision. Reassess affected evidence after further changes.

For example, a successful accessibility scan can establish that a control has a label. If the criterion also asks whether the wording helps a new operator recover, ask a person to judge that specific question. Avoid repeating the scan manually.

## Read the result

- **Covered** — no further check is needed for the evaluated behavior.
- **Automation outstanding** — keep the gap visible without assigning duplicate manual work.
- **Human judgment needed** — list independent checks with a reason, priority, status, Arrange, Act, Assert, evidence and cleanup.
- **Insufficient evidence** — identify the missing information. Do not infer completion.

A pending check normally accompanies the draft. Carry mandatory checks forward to Step 8 and respect earlier explicit gates. The planner never publishes a checklist or changes an environment.

## Verify the examples

Run `python3 -B tests/test_examples.py -v` from this directory. The offline checks validate the example assessments against the expected outcomes. To evaluate an agent, supply only the [requests](examples/input.md) and ask for numbered Markdown responses with the same case numbers. Review decisions against the [scenarios](tests/scenarios.md). The automated example checks do not invoke a model.

For Android, the optional `android-manual-test-plan` companion selects appropriate devices and can assist with explicitly requested sessions. Planning alone leaves devices untouched.
