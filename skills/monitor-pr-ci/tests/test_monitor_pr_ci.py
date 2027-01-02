"""Offline behavior checks for the single-observation evaluator."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "monitor_pr_ci.py"


def sample(name="passing"):
    return json.loads((ROOT / "examples" / (name + ".json")).read_text(encoding="utf-8"))


def run(data, *flags):
    body = data if isinstance(data, str) else json.dumps(data)
    proc = subprocess.run([sys.executable, "-B", str(SCRIPT), *flags],
                          input=body, capture_output=True, text=True, timeout=10)
    result = json.loads(proc.stdout)
    if proc.returncode != result["exit_code"] or proc.stderr:
        raise AssertionError((proc.returncode, proc.stderr, result))
    return result


class MonitorTests(unittest.TestCase):
    def test_examples(self):
        for name, code in [("passing", 0), ("pending", 8), ("failing", 1)]:
            with self.subTest(name=name):
                result = run(sample(name))
                self.assertEqual(result["exit_code"], code)
                self.assertEqual(result["candidates"], [])
                self.assertIsNone(result["next_poll"])

    def test_missing_policy(self):
        data = sample()
        data.update(jobs=[], required=[], deferred={})
        self.assertEqual(run(data)["exit_code"], 3)
        data["no_required_policy"] = True
        self.assertIn("exemption", run(data))
        data["complete"] = False
        self.assertEqual(run(data)["exit_code"], 3)

    def test_new_head_during_read(self):
        data = sample("failing")
        data["confirmed"] = ["h3", "b1"]
        result = run(data, "--watch")
        self.assertEqual(result["candidates"], [])
        self.assertEqual(result["exit_code"], 3)

    def test_stale_results(self):
        for field, value in [("current", False), ("base", "b0"), ("head", "h1"),
                             ("mapping", ["m2", "h2", "b0"]), ("tested", "other")]:
            with self.subTest(field=field):
                data = sample()
                data["jobs"][1][field] = value
                result = run(data)
                self.assertEqual(result["checks"]["ui"], "STALE")
                self.assertEqual(result["exit_code"], 3)

    def test_advisory_failure(self):
        data = sample()
        data["deferred"] = {}
        data["jobs"][1]["status"] = "failed"
        result = run(data)
        self.assertEqual(result["advisory"], ["ui"])
        self.assertEqual(result["exit_code"], 0)

    def test_deferred_cases(self):
        for status, code in [(None, 3), ("filtered", 3), ("skipped", 3), ("failed", 1),
                             ("passed", 0), ("unrecognized", 3)]:
            with self.subTest(status=status):
                data = sample()
                data["jobs"][1]["tests"] = {"export.retry": status} if status else {}
                result = run(data)
                self.assertEqual(result["exit_code"], code)
                if status == "filtered":
                    self.assertEqual(result["test_details"]["ui"]["export.retry"], "filtered")

    def test_exempt_skip_cannot_hide_deferred_case(self):
        data = sample()
        data["jobs"][0]["status"] = "skipped"
        self.assertEqual(run(data)["exit_code"], 3)
        data["allowed_skips"] = ["build"]
        self.assertEqual(run(data)["exit_code"], 0)
        data["deferred"]["build"] = ["smoke"]
        self.assertEqual(run(data)["exit_code"], 3)

    def test_startup_period(self):
        data = sample("pending")
        data.update(jobs=[], startup_until=120)
        self.assertEqual(run(data, "--watch")["exit_code"], 8)
        data["elapsed"] = 120
        self.assertEqual(run(data, "--watch")["exit_code"], 3)

    def test_deadline_and_retry_after(self):
        data = sample("pending")
        data["retry_after"] = 90
        self.assertEqual(run(data, "--watch")["next_poll"], 90)
        result = run(data, "--watch", "--deadline", "80")
        self.assertIsNone(result["next_poll"])
        self.assertEqual(result["stop_after"], 10)
        self.assertEqual(run(data, "--watch", "--deadline", "70")["exit_code"], 4)

    def test_progress_resets_delay_only(self):
        data = sample("pending")
        for age, expected in [(0, 15), (120, 30), (600, 60), (1800, 120)]:
            data["elapsed"] = age
            self.assertEqual(run(data, "--watch")["next_poll"], expected)
        data["since_progress"] = 1
        self.assertEqual(run(data, "--watch")["next_poll"], 15)

    def test_closed_and_merged(self):
        for state in ("closed", "merged"):
            data = sample("failing")
            data["state"] = state
            result = run(data, "--watch")
            self.assertEqual(result["exit_code"], 5)
            self.assertFalse(result["candidates"])

    def test_invalid_input_and_duplicates(self):
        data = sample()
        data["jobs"].append(data["jobs"][0])
        for bad in [data, {}, '{"head":"one","head":"two"}', 'broken']:
            self.assertEqual(run(bad)["exit_code"], 2)

    def test_read_only_and_controls(self):
        data = sample("failing")
        result = run(data, "--watch")
        self.assertEqual(result["candidates"][0]["action"], "rerun")
        for flags in [("--observe-only",), ("--no-rerun",), ("--limit", "0"),
                      ("--deadline", "60")]:
            self.assertFalse(run(data, "--watch", *flags)["candidates"])

    def test_unconfirmed_or_stale_incident(self):
        for patch in [dict(safe=False), dict(cause="assertion"), dict(cause="intentional"),
                      dict(incident="new"), dict(current=False), dict(status="pending")]:
            data = sample("failing")
            data["jobs"][0].update(patch)
            self.assertFalse(run(data, "--watch")["candidates"])

    def test_resume_budget(self):
        data = sample("failing")
        entry = data["incidents"]["build-runner-loss"]
        entry["retries"] = 2
        self.assertFalse(run(data, "--watch")["candidates"])
        self.assertTrue(run(data, "--watch", "--limit", "3")["candidates"])
        entry["in_flight"] = True
        self.assertFalse(run(data, "--watch", "--limit", "3")["candidates"])

    def test_time_alone_cannot_cancel(self):
        data = sample("pending")
        data["jobs"][0].update(idle_seconds=1200, stall_threshold=600)
        result = run(data, "--watch")
        self.assertEqual(result["suspected_stalls"], ["build"])
        self.assertEqual(result["candidates"], [])
        self.assertEqual(result["exit_code"], 8)

    def test_stalled_replacement(self):
        data = sample("failing")
        job = data["jobs"][0]
        job.update(status="running", cause="confirmed_stall")
        self.assertEqual(run(data, "--watch")["candidates"][0]["action"], "restart_stalled")
        for flag in ["--no-rerun", "--no-restart-stalled", "--observe-only"]:
            self.assertFalse(run(data, "--watch", flag)["candidates"])
        job["status"] = "queued"
        self.assertFalse(run(data, "--watch")["candidates"])

    def test_one_conflict_handoff_for_multiple_jobs(self):
        data = sample("failing")
        data["jobs"][0].update(status="blocked", cause="conflict")
        data["jobs"].append(dict(data["jobs"][0], key="integration", run="102"))
        data["required"].append("integration")
        result = run(data, "--watch")
        self.assertEqual([c["action"] for c in result["candidates"]], ["delegate_conflict"])
        self.assertEqual(set(result["gaps"]), {"build", "integration"})

    def test_conflict_handoff_only(self):
        data = sample("failing")
        data["jobs"][0].update(status="blocked", cause="conflict")
        self.assertEqual(run(data, "--watch")["candidates"][0]["action"], "delegate_conflict")
        self.assertFalse(run(data)["candidates"])
        self.assertFalse(run(data, "--watch", "--observe-only")["candidates"])
        self.assertFalse(run(data, "--watch", "--no-rebase")["candidates"])
        data["rebase_used"] = True
        self.assertFalse(run(data, "--watch")["candidates"])


if __name__ == "__main__":
    unittest.main()
