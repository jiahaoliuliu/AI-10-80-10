"""Run the documented cases against isolated implementations."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = (ROOT / 'examples/output.md').read_text().split('```python\n')[1].split('```')[0]


def run_cases(*targets, comparison='>=', label='Shipping'):
    with tempfile.TemporaryDirectory() as work:
        (Path(work) / 'test_shipping.py').write_text(EXAMPLE)
        (Path(work) / 'shipping.py').write_text(
            f'def shipping_fee(amount): return 0 if amount {comparison} 100 else 5\n'
            f'def delivery_label(provider): return "{label} " + str(provider())\n')
        return subprocess.run([sys.executable, '-B', '-m', 'unittest', '-v', *targets],
                              cwd=work, text=True, capture_output=True)


class ExampleTests(unittest.TestCase):
    def test_boundary_regression(self):
        # Arrange
        target = 'test_shipping.Fees.test_free_at_threshold'
        # Act
        result = run_cases(target, comparison='>')
        # Assert
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('5 != 0', result.stderr)

    def test_failure_isolation(self):
        # Arrange
        defect = '>'
        # Act
        result = run_cases(comparison=defect)
        # Assert
        self.assertIn('Ran 2 tests', result.stderr)
        self.assertIn('FAIL: test_free_at_threshold', result.stderr)
        self.assertRegex(result.stderr, r'test_label_shows_supplied_fee .* ok')
        self.assertIn('FAILED (failures=1)', result.stderr)

    def test_independent_failures_remain_visible(self):
        # Arrange
        defects = dict(comparison='>', label='Unexpected')
        # Act
        result = run_cases(**defects)
        # Assert
        self.assertIn('FAILED (failures=2)', result.stderr)

    def test_corrected_suite(self):
        # Arrange
        inclusive = '>='
        # Act
        result = run_cases(comparison=inclusive)
        # Assert
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Ran 2 tests', result.stderr)

    def test_reverse_order(self):
        # Arrange
        order = ['test_shipping.Fees', 'test_shipping.Delivery']
        # Act
        result = run_cases(*order)
        # Assert
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Ran 2 tests', result.stderr)

    def test_explicit_sections(self):
        # Arrange
        cases = EXAMPLE.split('def test_')[1:]
        # Act
        sections = [re.findall(r'# (\w+)\n +\S', case) for case in cases]
        # Assert
        self.assertEqual(sections, [['Arrange', 'Act', 'Assert']] * 2)

    def test_local_links(self):
        # Arrange
        pages = ROOT.rglob('*.md')
        # Act
        missing = [link for page in pages for link in re.findall(r'\]\(([^)]+)\)', page.read_text())
                   if not (page.parent / link).is_file()]
        # Assert
        self.assertEqual(missing, [])


if __name__ == '__main__':
    unittest.main()
