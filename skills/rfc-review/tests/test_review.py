"""Check the example review against the supplied proposal, without a live agent."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'examples'
REQUEST = (ROOT / 'input.md').read_text(encoding='utf-8')
REVIEWS = (ROOT / 'output.md').read_text(encoding='utf-8').split('# Review v2')


class ReviewExample(unittest.TestCase):
    def test_traceability(self):
        criteria = re.findall(r'^- (AC\d+)', REQUEST, re.M)
        self.assertEqual(len(criteria), 3)
        for report in REVIEWS:
            rows = [line.strip('|').split('|') for line in report.splitlines()
                    if line.startswith('| AC')]
            self.assertCountEqual([row[0].strip() for row in rows], criteria)
            for _, evidence, status, check in rows:
                sections = re.findall(r'§\d+', evidence)
                self.assertTrue(sections and status.strip() and check.strip())
                for section in sections:
                    self.assertIn('- ' + section + ' ', REQUEST)

    def test_blocker_and_verdict(self):
        first, revised = REVIEWS
        self.assertIn('F1 · P1', first)
        self.assertRegex(first, r'AC2 .*Conflicting')
        self.assertIn('**Not ready.', first)
        self.assertIn('F1 closed', revised)
        self.assertRegex(revised, r'AC2 .*Covered')
        self.assertIn('**Ready.', revised)

    def test_no_execution_claim(self):
        self.assertIn('test results and developer approval are pending', REVIEWS[1])


if __name__ == '__main__':
    unittest.main()
