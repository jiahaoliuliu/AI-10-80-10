"""Summarize bounded, sanitized JSON evidence. No network, file or command execution."""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET

MAX_BYTES = 2 * 1024 * 1024
ERROR = re.compile(r"error|exception|failed|failure|assert|timeout|timed out|denied|"
                   r"terminated|\bOOM\b|out of memory|cancelled|canceled|killed", re.I)
PRIVATE = re.compile(r"password|passwd|secret|token|authorization|bearer|cookie|api[-_ ]?key|"
                     r"private key|credential|://|[\w.+-]+@[\w.-]+|/(?:Users|home)/", re.I)
VOLATILE = re.compile(r"\b\d{2}:\d{2}:\d{2}(?:\.\d+)?\b|\b0x[0-9a-f]+\b", re.I)
STATES = {"passed", "failed", "error", "skipped", "cancelled", "filtered",
          "missing", "unknown", "running", "queued", "blocked", "timed_out"}
FAILURES = {"failed", "error", "timed_out"}


def require(condition):
    if not condition:
        raise ValueError("Invalid evidence")


def label(value):
    require(isinstance(value, str) and 0 < len(value) <= 256 and value.isprintable()
            and value.strip() == value)
    return value


def clean(value):
    if isinstance(value, dict):
        return {key: clean(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clean(item) for item in value]
    if isinstance(value, str):
        return "[redacted]" if PRIVATE.search(value) else value[:240]
    return value


def excerpt(log):
    require(isinstance(log, str))
    matches = []
    for n, line in enumerate(log.splitlines(), 1):
        if ERROR.search(line):
            matches.append({"line": n, "text": clean(line)})
            if len(matches) == 5:
                break
    return matches


def signature(key, message):
    normalized = " ".join(VOLATILE.sub("", message).lower().split())
    if not normalized or normalized == "[redacted]":
        return None
    return hashlib.sha256((key + "\n" + normalized).encode()).hexdigest()[:20]


def junit(xml):
    require(isinstance(xml, str) and "\x00" not in xml
            and not re.search(r"<!\s*(?:DOCTYPE|ENTITY)", xml, re.I))
    root = ET.fromstring(xml)
    for case in root.iter():
        if case.tag.split("}")[-1] != "testcase":
            continue
        name = label(case.get("name"))
        if case.get("classname"):
            name = case.get("classname") + "." + name
        status = "passed"
        for field in ("status", "result"):
            value = case.get(field, "").strip().lower()
            if value in {"failure", "failed", "error", "timeout", "timed_out"}:
                status = "failed"
                break
            if value in {"skipped", "notrun", "not_run", "disabled", "ignored", "filtered", "excluded"}:
                status = "filtered" if value == "filtered" else "skipped"
            elif value not in {"", "run", "completed", "pass", "passed", "success"}:
                status = "unknown"
        details = ""
        for child in case:
            tag = child.tag.split("}")[-1]
            if tag in {"failure", "error", "flakyFailure", "rerunFailure", "flakyError", "rerunError"}:
                status = "failed"
                details = child.get("message") or child.text or ""
                break
            if status != "failed":
                if tag == "skipped":
                    status = "skipped"
                elif tag not in {"system-out", "system-err", "properties"}:
                    status = "unknown"
        yield dict(id=name, status=status, duration=case.get("time"), message=details)


def tests(job):
    cases = job.get("tests", [])
    require(isinstance(cases, list))
    if "junit" in job:
        cases = cases + list(junit(job["junit"]))
    expected = job.get("expected", [])
    require(isinstance(expected, list))
    observed = {}
    evidence = []
    for case in cases:
        key, status = label(case["id"]), label(case["status"])
        require(status in STATES)
        observed.setdefault(key, set()).add(status)
        if status != "passed" and len(evidence) < 10:
            evidence.append({k: str(case[k])[:1024] for k in
                             ("id", "status", "expected", "actual", "message", "frame", "duration")
                             if case.get(k) is not None})
    gaps = sorted({label(k) for k in expected if observed.get(k) != {"passed"}})
    failed = sorted(k for k, states in observed.items() if states & FAILURES)
    return dict(records=len(cases), failures=failed, unmet=gaps, evidence=evidence)


def history(items):
    require(isinstance(items, list))
    counts = dict(correction=0, retry=0, restart=0, rebase=0)
    seen = set()
    attempts = []
    for entry in items:
        operation = label(entry["id"])
        require(operation not in seen and entry["kind"] in counts)
        seen.add(operation)
        if entry["kind"] != "correction" or entry["result"] == "failed":
            counts[entry["kind"]] += 1
        for field in ("result", "revision", "hypothesis", "action"):
            label(entry[field])
        attempts.append({k: entry[k] for k in ("id", "kind", "result", "revision", "hypothesis", "action")})
    return dict(attempts=attempts, retries=counts["retry"] + counts["restart"],
                unsuccessful_corrections=counts["correction"], rebases=counts["rebase"],
                unresolved=any(i["result"] not in {"passed", "failed"} for i in items))


def analyze(data):
    require(isinstance(data, dict))
    head, base = label(data["head"]), label(data["base"])
    jobs = data["jobs"]
    require(isinstance(jobs, list) and 0 < len(jobs) <= 200)
    rows, parents = {}, {}
    for job in jobs:
        key = label(job["key"])
        require(key not in rows and type(job["attempt"]) is int and job["attempt"] > 0)
        state = label(job["status"])
        require(state in STATES)
        tested = label(job["tested"])
        current = (job.get("current") is True and job.get("head") == head
                   and job.get("base") == base and (tested == head or
                   job.get("mapping") == [tested, head, base]))
        report = tests(job)
        lines = excerpt(job.get("log", ""))
        marker = job.get("diagnostic") or (lines[0]["text"] if lines else "")
        require(isinstance(marker, str) and isinstance(job.get("diagnostic", ""), str))
        if not marker and report["failures"]:
            marker = json.dumps(report["failures"])
        fingerprint = signature(key, marker)
        matches = []
        for prior in job.get("comparisons", []):
            require(isinstance(prior["diagnostic"], str))
            prior_sig = signature(key, prior["diagnostic"])
            matches.append(dict(revision=label(prior["revision"]),
                                comparable=prior.get("comparable") is True,
                                same_signature=bool(fingerprint and prior_sig == fingerprint)))
        row = dict(key=key, run=label(job["run"]), attempt=job["attempt"], tested=tested,
                   current=current, status=state, excerpts=lines, tests=report,
                   signature=fingerprint, diagnostic=job.get("diagnostic"), comparisons=matches)
        if "incident" in job:
            row["incident"] = label(job["incident"])
        rows[key] = row
        if job.get("blocked_by") is not None:
            require(state in {"cancelled", "blocked", "skipped", "missing"})
            parents[key] = label(job["blocked_by"])
    groups = {}
    for key, row in rows.items():
        root, seen = key, set()
        while root in parents:
            require(root not in seen)
            seen.add(root)
            root = parents[root]
            require(root in rows and rows[root]["current"] == row["current"])
        if seen:
            require(rows[root]["status"] in FAILURES or rows[root]["tests"]["failures"])
        groups.setdefault(root, []).append(key)
    ledger = data.get("history", {})
    require(isinstance(ledger, dict))
    histories = [dict(incident=label(k), **history(v)) for k, v in ledger.items()]
    return clean(dict(request=label(data["request"]), head=head, base=base,
                      observations=list(rows.values()), groups=[
                          dict(primary=k, affected=v) for k, v in groups.items()],
                      history=histories, history_complete=data.get("history_complete") is True,
                      diagnostic_only=True))


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def main():
    try:
        raw = sys.stdin.buffer.read(MAX_BYTES + 1)
        require(len(raw) <= MAX_BYTES)
        result = analyze(json.loads(raw.decode("utf-8"), object_pairs_hook=unique))
        print(json.dumps(result, sort_keys=True))
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError, ET.ParseError):
        print(json.dumps({"error": "Invalid or oversized evidence. Check the evidence contract."}))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
