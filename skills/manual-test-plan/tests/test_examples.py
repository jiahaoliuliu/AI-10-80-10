"""Regression checks for the published examples, without an agent or network."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = (ROOT / 'examples/output.md').read_text(encoding='utf-8')
CASES = {int(key): body for key, body in re.findall(
    r'^## (\d+)\. (.*?)(?=^## |\Z)', OUTPUT, re.M | re.S)}


class AssessmentExamples(unittest.TestCase):
    def test_requests_and_responses_match(self):
        # Arrange
        requests = (ROOT / 'examples/input.md').read_text(encoding='utf-8')
        # Act
        numbers = re.findall(r'^(\d+)\. ', requests, re.M)
        # Assert
        self.assertEqual(list(map(int, numbers)), list(range(1, 8)))
        self.assertEqual(list(CASES), list(range(1, 8)))

    def test_only_human_gaps_generate_cases(self):
        # Arrange
        expected = {3: ['MT-01'], 4: ['MT-02'], 7: ['MT-03']}
        # Act
        ids = {n: re.findall(r'MT-\d+', body) for n, body in CASES.items()}
        # Assert
        self.assertEqual({n: items for n, items in ids.items() if items}, expected)
        self.assertNotIn('[x]', OUTPUT.lower())

    def test_complete_and_incomplete_empty_plans(self):
        # Arrange
        outcomes = {1: 'No additional manual testing required', 2: 'Validation is incomplete',
                    5: 'Validation is blocked', 6: 'Assessment incomplete'}
        # Act
        reports = {n: CASES[n] for n in outcomes}
        # Assert
        for n, report in reports.items():
            with self.subTest(case=n):
                self.assertIn('Zero manual scenarios', report)
                self.assertIn(outcomes[n], report)
                self.assertNotIn('[ ]', report)

    def test_pending_automation_is_routed(self):
        # Arrange
        report = CASES[2]
        # Act
        actions = re.findall(r'(?:Track|Recommend) [^.]+', report)
        # Assert
        self.assertEqual(len(actions), 2)
        self.assertIn('queued persistence job', actions[0])
        self.assertIn('integration test', actions[1])

    def test_human_checks_are_actionable(self):
        # Arrange
        fields = ['Arrange', 'Act', 'Assert', 'Evidence', 'Cleanup']
        # Act
        plans = [CASES[n] for n in (3, 4, 7)]
        # Assert
        for plan in plans:
            with self.subTest(plan=plan.splitlines()[0]):
                self.assertRegex(plan, r'AC\d+ · P[0-3] · (Pending|Blocked)')
                self.assertEqual(re.findall(r'\*\*(\w+)\*\*', plan), fields)
                self.assertRegex(plan, r'\*\*Act\*\*\s+1\.')

    def test_blocked_low_priority_check_is_preserved(self):
        # Arrange
        report = CASES[7]
        # Act
        items = [line for line in report.splitlines() if line.startswith('- [ ]')]
        # Assert
        self.assertEqual(len(items), 1)
        self.assertIn('P3 · Blocked', items[0])
        self.assertIn('Mandatory for Step 8', items[0])

    def test_links_resolve_in_installed_package(self):
        # Arrange
        pages = ROOT.rglob('*.md')
        # Act
        missing = [link for page in pages for link in re.findall(
            r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')) if not (page.parent / link).is_file()]
        # Assert
        self.assertEqual(missing, [])


if __name__ == '__main__':
    unittest.main()
