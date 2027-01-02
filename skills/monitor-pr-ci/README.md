# Monitor pull request CI

Check one pull or merge request or follow its current revision through CI. The monitor verifies required jobs and individual deferred cases, including external pipelines and verified merge builds. It never advances the request to review.

- “How is CI on request 12?” returns one read-only report.
- “Watch request 12 for 30 minutes. Observe only.” disables all automatic recovery.
- “Monitor this draft, allow three retries and disable rebasing.” keeps stalled-job recovery enabled within that budget.
- “Resume the background watch.” reuses a registered session when available.

An active watch defaults to 60 minutes. Confirmed transient reruns and isolated stalled-job replacements share two automatic attempts per incident. A confirmed conflict can trigger a handoff to the single resolution owner. The monitor never rebases a branch. The existing --no-rebase flag disables automatic conflict handoff. All three are enabled by default within granted authority. Read the [recovery safeguards](references/monitoring-policy.md) before enabling writes. No forced pushes, blind retries or automatic workflow cancellation.

The optional `diagnose-ci-failure` skill compares job evidence, baseline results and approved behavior. It returns a diagnosis and next action using the same incident history. The monitor owns infrastructure recovery.

## Evaluate a snapshot

From this directory, run the standard-library Python helper with normalized input.

```sh
python3 scripts/monitor_pr_ci.py < examples/passing.json
python3 scripts/monitor_pr_ci.py --watch --no-rebase --limit 2 < examples/failing.json
python3 scripts/monitor_pr_ci.py --watch --observe-only --deadline 1800 < examples/pending.json
python3 -B -m unittest discover -s tests
```

The helper evaluates one observation, including suggested actions and polling delay. The agent supplies live data through available integrations, performs authorized operations, records state and schedules subsequent reads. Running the script alone never contacts a provider or starts a watcher.

See the [input contract and exit codes](references/provider-contract.md), [example request](examples/input.md), [example response](examples/output.md) and [behavioral scenarios](tests/scenarios.md).
