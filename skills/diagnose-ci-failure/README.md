# Diagnose CI failures

Use this skill with a failed job, a pull or merge request, or sanitized evidence from an external provider. It separates the underlying failure from downstream symptoms and checks whether the proposed change introduced it.

- “Why did the integration tests fail? Diagnose only.”
- “Reproduce this failure locally if the project can run safely in isolation.”
- “Investigate these checks and coordinate recovery within the approved plan.”

Standalone analysis is read-only. During an authorized Step 6 workflow the skill can coordinate scoped corrections. The monitor retains control of infrastructure recovery, the original deadline and the shared retry budget. No helper is required to interpret supplied evidence manually.

## Offline helper

From this directory, use Python 3 with the standard library.

```sh
python3 -B scripts/diagnose_ci_failure.py < examples/code-failure.json
python3 -B scripts/diagnose_ci_failure.py < examples/infrastructure-failure.json
python3 -B scripts/diagnose_ci_failure.py < examples/flaky-test.json
python3 -B -m unittest discover -s tests
```

The script summarizes evidence only. A successful process exit does not indicate passing CI. Review the [evidence contract](references/evidence-contract.md), [classification guide](references/failure-classification.md) and [recovery policy](references/recovery-policy.md).

See the [example request](examples/input.md), [simulated diagnosis](examples/output.md) and [behavioral scenarios](tests/scenarios.md).
