"""Verify the documented plan contract without invoking an agent."""
from pathlib import Path
import re
import unittest

EXAMPLES = Path(__file__).resolve().parents[1] / 'examples'
REQUEST = (EXAMPLES / 'input.md').read_text(encoding='utf-8')
PLAN = (EXAMPLES / 'output.md').read_text(encoding='utf-8')


class PlanExample(unittest.TestCase):
    def test_coverage(self):
        criteria = re.findall(r'^- (AC\d+) ', REQUEST, re.M)
        self.assertEqual(criteria, ['AC1', 'AC2', 'AC3'])
        rows = [line.strip('|').split('|') for line in PLAN.splitlines()
                if line.startswith('| AC')]
        self.assertCountEqual([row[0].strip() for row in rows], criteria)
        tasks = re.findall(r'^- (T\d+) ', PLAN, re.M)
        self.assertEqual(tasks, ['T1', 'T2', 'T3', 'T4'])
        for criterion, refs, check, expected in rows:
            self.assertTrue(check.strip() and expected.strip(), criterion)
            self.assertTrue({ref.strip() for ref in refs.split(',')} <= set(tasks), criterion)

    def test_commands_from_evidence(self):
        commands = r'`(\./gradlew [^`]+)`'
        expected = re.findall(commands, REQUEST)
        self.assertTrue(expected)
        self.assertCountEqual(re.findall(commands, PLAN), expected)

    def test_approval_sequence(self):
        stages = re.findall(r'^## (.+)$', PLAN, re.M)
        self.assertEqual(stages, ['Plan v1 · Awaiting approval',
                                  'Plan v2 · Awaiting approval',
                                  'After explicit approval · Approved'])
        self.assertIn('once implementation is requested', PLAN.split('## ')[-1])


if __name__ == '__main__':
    unittest.main()
