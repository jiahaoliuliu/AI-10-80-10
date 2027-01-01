"""Offline diagnostic evidence tests. No provider or local checkout is needed."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "diagnose_ci_failure.py"


def sample(name="code-failure"):
    return json.loads((ROOT / "examples" / (name + ".json")).read_text(encoding="utf-8"))


def run(data, code=0):
    proc = subprocess.run([sys.executable, "-B", str(SCRIPT)],
                          input=data if isinstance(data, str) else json.dumps(data),
                          text=True, capture_output=True, timeout=10)
    if proc.returncode != code or proc.stderr:
        raise AssertionError((proc.returncode, proc.stderr, proc.stdout[:200]))
    return json.loads(proc.stdout)


class TriageTests(unittest.TestCase):
    def test_downstream_cancellation(self):
        result = run(sample())
        self.assertEqual(result["groups"], [{"primary": "integration",
                                             "affected": ["integration", "package"]}])
        case = result["observations"][0]["tests"]["evidence"][0]
        self.assertEqual((case["expected"], case["actual"]), ("1", "2"))

    def test_parallel_jobs(self):
        data = sample()
        data["jobs"][1] = dict(data["jobs"][0], key="another")
        self.assertEqual(len(run(data)["groups"]), 2)

    def test_cycle_and_missing_parent(self):
        for parent in ("package", "absent"):
            data = sample()
            data["jobs"][1]["blocked_by"] = parent
            self.assertIn("error", run(data, 2))

    def test_stale_attempt(self):
        data = sample("flaky-test")
        for field, value in [("head", "old"), ("base", "old"), ("current", False)]:
            job = data["jobs"][0]
            before = job[field]
            job[field] = value
            self.assertFalse(run(data)["observations"][0]["current"])
            job[field] = before

    def test_synthetic_mapping(self):
        data = sample("flaky-test")
        job = data["jobs"][0]
        job["tested"] = "m3"
        self.assertFalse(run(data)["observations"][0]["current"])
        job["mapping"] = ["m3", "h2", "b1"]
        self.assertTrue(run(data)["observations"][0]["current"])

    def test_signature_and_history(self):
        result = run(sample("infrastructure-failure"))
        self.assertTrue(result["observations"][0]["comparisons"][0]["same_signature"])
        self.assertEqual(result["history"][0]["retries"], 1)
        self.assertTrue(result["diagnostic_only"])

    def test_signature_retains_values(self):
        data = sample("infrastructure-failure")
        job = data["jobs"][0]
        job["diagnostic"] = "Expected 1, got 2"
        job["comparisons"][0]["diagnostic"] = "Expected 1, got 3"
        row = run(data)["observations"][0]
        self.assertFalse(row["comparisons"][0]["same_signature"])
        self.assertEqual(row["diagnostic"], job["diagnostic"])

    def test_oom_is_evidence_only(self):
        data = sample("flaky-test")
        data["jobs"][0].update(log="OOM", junit="<testsuite/>")
        row = run(data)["observations"][0]
        self.assertEqual(row["excerpts"][0]["text"], "OOM")
        self.assertTrue(row["signature"])
        self.assertNotIn("cause", row)

    def test_bounded_redaction(self):
        data = sample("flaky-test")
        data["jobs"][0].update(log="error token=HIDDEN\n" + ("failed " + "x" * 800 + "\n") * 12,
                               diagnostic="https://private.invalid/HIDDEN")
        result = run(data)
        excerpts = result["observations"][0]["excerpts"]
        self.assertEqual(len(excerpts), 5)
        self.assertTrue(all(len(item["text"]) <= 240 for item in excerpts))
        self.assertNotIn("HIDDEN", str(result))

    def test_junit_retry_preserves_original(self):
        result = run(sample("flaky-test"))
        self.assertFalse(result["history_complete"])
        self.assertEqual(result["observations"][0]["tests"]["failures"], ["Favorites.empty"])

    def test_junit_attributes_never_count_unknown_or_filtered_as_passed(self):
        data = sample("flaky-test")
        for attr in ['status="filtered"', 'status="disabled"', 'result="skipped"',
                     'status="unexpected"', 'status="run" result="failed"']:
            with self.subTest(attr=attr):
                data["jobs"][0]["junit"] = '<testcase name="Favorites.empty" ' + attr + '/>'
                self.assertEqual(run(data)["observations"][0]["tests"]["unmet"], ["Favorites.empty"])

    def test_namespace_success(self):
        data = sample("flaky-test")
        data["jobs"][0]["junit"] = '<testcase xmlns="urn:tests" name="Favorites.empty"/>'
        self.assertEqual(run(data)["observations"][0]["tests"]["unmet"], [])

    def test_zero_skipped_or_filtered(self):
        for status in (None, "skipped", "filtered"):
            data = sample()
            data["jobs"].pop()
            tests = [{"id": "Favorites.reopen", "status": status}] if status else []
            data["jobs"][0].update(status="passed", tests=tests)
            self.assertEqual(run(data)["observations"][0]["tests"]["unmet"], ["Favorites.reopen"])

    def test_mixed_attempts(self):
        data = sample()
        data["jobs"][0]["tests"].append({"id": "Favorites.reopen", "status": "passed"})
        self.assertEqual(run(data)["observations"][0]["tests"]["unmet"], ["Favorites.reopen"])

    def test_unresolved_and_shared_counts(self):
        data = sample("infrastructure-failure")
        attempts = data["history"]["runner-loss"]
        attempts.extend([dict(attempts[0], id="op2", kind="restart", result="pending"),
                         dict(attempts[0], id="op3", kind="correction")])
        counts = run(data)["history"][0]
        self.assertEqual((counts["retries"], counts["unsuccessful_corrections"]), (2, 1))
        self.assertTrue(counts["unresolved"])

    def test_duplicate_attempt(self):
        data = sample("infrastructure-failure")
        data["history"]["runner-loss"] *= 2
        self.assertIn("error", run(data, 2))

    def test_invalid_or_oversized_input(self):
        for raw in ('{"x":1,"x":2}', '{}', 'x' * 2100000):
            self.assertIn("error", run(raw, 2))

    def test_untrusted_xml(self):
        data = sample("flaky-test")
        for xml in ["<testsuite>", "<!DOCTYPE x><x/>", "<!ENTITY x 'test'>"]:
            data["jobs"][0]["junit"] = xml
            self.assertIn("error", run(data, 2))


if __name__ == "__main__":
    unittest.main()
