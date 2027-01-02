"""Evaluate one normalized CI snapshot. No network, Git, scheduling or mutations."""
import argparse
import json
import sys

GROUPS = {
    "QUEUED": "queued pending scheduled waiting_for_runner created",
    "RUNNING": "running in_progress executing",
    "PASSED": "passed pass success succeeded",
    "FAILED": "failed fail failure error",
    "CANCELLED": "cancelled canceled cancel",
    "SKIPPED": "skipped skipping",
    "TIMED_OUT": "timed_out timeout",
    "BLOCKED": "blocked action_required waiting_for_approval manual",
    "MISSING": "missing", "STALE": "stale", "UNKNOWN": "unknown"
}
STATES = {word: status for status, words in GROUPS.items() for word in words.split()}
CODES = {"satisfied": 0, "failed": 1, "error": 2, "blocked": 3,
         "deadline": 4, "closed": 5, "merged": 5, "pending": 8}


def require(condition):
    if not condition:
        raise ValueError("Invalid snapshot")


def natural(n):
    require(type(n) is int and n >= 0)
    return n


def text(s):
    require(isinstance(s, str) and s.strip())
    return s


def names(items):
    require(isinstance(items, list))
    result = {text(item) for item in items}
    require(len(items) == len(result))
    return result


def normalize(value):
    return STATES.get(text(value).strip().lower().replace("-", "_").replace(" ", "_"), "UNKNOWN")


def delay(age, retry_after=0):
    interval = 15 if age < 120 else 30 if age < 600 else 60 if age < 1800 else 120
    return max(interval, retry_after)


def recovery(job, state, policy, ledger):
    """Candidates are recommendations only. The caller must enforce live preconditions."""
    incident = job.get("incident")
    if not incident or job.get("safe") is not True or incident not in ledger:
        return None
    record = ledger[incident]
    if record.get("in_flight") is not False:
        return None
    cause = job.get("cause")
    if cause == "conflict" and state in {"BLOCKED", "FAILED"}:
        if policy["rebase"] and natural(record["rebases"]) == 0 and not policy["rebase_used"]:
            return "delegate_conflict"
        return None
    if not policy["rerun"] or natural(record["retries"]) >= policy["limit"]:
        return None
    if state == "RUNNING" and cause == "confirmed_stall" and policy["restart_stalled"]:
        return "restart_stalled"
    if state in {"FAILED", "CANCELLED", "TIMED_OUT"} and cause == "transient_infrastructure":
        return "rerun"
    return None


def evaluate(data, *, watch=False, observe_only=False, rerun=True, restart_stalled=True,
             rebase=True, limit=2, deadline=3600):
    require(isinstance(data, dict) and natural(limit) <= 3 and natural(deadline) > 0)
    lifecycle = data["state"]
    require(lifecycle in ("open", "closed", "merged"))
    elapsed = natural(data["elapsed"] if watch else data.get("elapsed", 0))
    active = watch and not observe_only and elapsed < deadline
    policy = dict(rerun=rerun, restart_stalled=restart_stalled, rebase=rebase,
                  limit=limit, rebase_used=data.get("rebase_used") is not False)
    out = dict(request=text(data["request"]), elapsed=elapsed, checks={}, gaps=[],
               failures=[], pending=[], advisory=[], candidates=[], next_poll=None,
               deferred={}, test_details={}, suspected_stalls=[], future=sorted(names(data.get("future", []))))

    def finish(verdict):
        out.update(verdict=verdict, exit_code=CODES[verdict])
        return out

    if lifecycle != "open":
        return finish(lifecycle)
    head, base = text(data["head"]), text(data["base"])
    out.update(head=head, base=base)
    if data.get("complete") is not True or data.get("confirmed") != [head, base]:
        out["gaps"].append("Incomplete discovery or comparison changed during observation")
        return finish("blocked")
    required = names(data["required"])
    deferred = data["deferred"]
    require(isinstance(deferred, dict))
    obligations = {text(k): names(v) for k, v in deferred.items()}
    require(all(obligations.values()))
    must = required | set(obligations)
    require(not must.intersection(out["future"]))
    skips = names(data.get("allowed_skips", []))
    require(skips <= required)
    jobs = data["jobs"]
    require(isinstance(jobs, list))
    index = {}
    for job in jobs:
        key = text(job["key"])
        require(key not in index and key not in out["future"])
        index[key] = job
    if not must:
        if data.get("no_required_policy") is not True:
            out["gaps"].append("No verified exemption from required checks")
        else:
            out["exemption"] = "Verified policy permits no current required checks"
    ledger = data.get("incidents", {})
    require(isinstance(ledger, dict))
    startup = elapsed < natural(data.get("startup_until", 0))
    for key in sorted(must | set(index)):
        job = index.get(key)
        state = "MISSING"
        if job is not None:
            state = normalize(job["status"])
            require(natural(job["attempt"]) > 0 and text(job["run"]))
            if (job.get("head"), job.get("base")) != (head, base) or job.get("current") is not True:
                state = "STALE"
            elif job.get("tested") != head:
                mapping = job.get("mapping")
                if not isinstance(job.get("tested"), str) or not job["tested"].strip() or mapping != [job["tested"], head, base]:
                    state = "STALE"
        out["checks"][key] = state
        if state in {"QUEUED", "RUNNING"} and "stall_threshold" in job:
            threshold = natural(job["stall_threshold"])
            require(threshold > 0)
            if natural(job["idle_seconds"]) >= threshold:
                out["suspected_stalls"].append(key)
        if key not in must:
            if state != "PASSED":
                out["advisory"].append(key)
            continue
        if state in {"RUNNING", "QUEUED"} or (startup and state in {"MISSING", "STALE"}):
            out["pending"].append(key)
        elif state in {"FAILED", "TIMED_OUT"}:
            out["failures"].append(key)
        elif state == "SKIPPED" and key in skips and key not in obligations:
            continue
        elif state != "PASSED":
            out["gaps"].append(key)
        if active and job and job.get("tested") and state != "STALE":
            action = recovery(job, state, policy, ledger)
            if action == "delegate_conflict":
                # All jobs in this observation share a single source/target pair.
                policy["rebase_used"] = True
            if action:
                out["candidates"].append(dict(key=key, action=action, incident=job["incident"],
                                              run=job["run"], attempt=job["attempt"]))
        if key in obligations:
            tests = job.get("tests", {}) if job and state == "PASSED" else {}
            require(isinstance(tests, dict))
            out["deferred"][key] = {}
            for case in sorted(obligations[key]):
                raw = tests.get(case, "missing")
                result = normalize(raw)
                if raw.lower() in ("filtered", "not_run", "not_executed"):
                    result = "MISSING"
                    out["test_details"].setdefault(key, {})[case] = raw.lower()
                out["deferred"][key][case] = result
                if state == "PASSED" and result != "PASSED":
                    group = "failures" if result in {"FAILED", "TIMED_OUT"} else "gaps"
                    out[group].append(key + "/" + case)

    if out["failures"] or out["gaps"]:
        return finish("failed" if out["failures"] else "blocked")
    if out["pending"]:
        if watch:
            if elapsed >= deadline:
                return finish("deadline")
            age = natural(data.get("since_progress", elapsed))
            wait = delay(age, natural(data.get("retry_after", 0)))
            if wait <= deadline - elapsed:
                out["next_poll"] = wait
            else:
                out["stop_after"] = deadline - elapsed
        return finish("pending")
    return finish("satisfied")


def unique_fields(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch", action="store_true", help="evaluate an active watch tick")
    parser.add_argument("--observe-only", action="store_true")
    for option in ("rerun", "restart-stalled", "rebase"):
        parser.add_argument("--no-" + option, dest=option.replace("-", "_"), action="store_false")
    parser.add_argument("--limit", type=int, choices=range(4), default=2)
    parser.add_argument("--deadline", type=int, default=3600, help="total watch budget in seconds")
    try:
        options = parser.parse_args()
        result = evaluate(json.load(sys.stdin, object_pairs_hook=unique_fields), **vars(options))
    except (ValueError, KeyError, TypeError, AttributeError):
        result = dict(exit_code=2, verdict="error", error="Invalid input. Check provider contract.")
    print(json.dumps(result, sort_keys=True))
    return result["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
