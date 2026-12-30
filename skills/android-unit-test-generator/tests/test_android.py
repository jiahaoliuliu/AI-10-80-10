"""Exercise the sample Android library in a disposable copy."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from xml.etree import ElementTree

FIXTURE = Path(__file__).resolve().parent / 'fixture'


class AndroidTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = shutil.copytree(FIXTURE, Path(folder.name) / 'fixture',
                                    ignore=shutil.ignore_patterns('build', '.gradle', '.kotlin'))
        self.source = self.root / 'src/test/java/BehaviorTest.kt'

    def run_suite(self, *args, failing=False):
        result = subprocess.run([os.environ.get('GRADLE_BIN', 'gradle'),
                                 'testDebugUnitTest', '--no-build-cache', '--rerun', *args],
                                cwd=self.root, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, timeout=300)
        self.assertEqual(result.returncode, int(failing), result.stdout[-3000:])
        reports = self.root / 'build/test-results/testDebugUnitTest'
        cases = [case for report in reports.glob('TEST-*.xml')
                 for case in ElementTree.parse(report).iter('testcase')]
        self.assertTrue(cases, result.stdout[-2000:])
        self.assertFalse(any(case.find('skipped') is not None or case.find('error') is not None
                             for case in cases))
        return cases

    def test_focused_kotlin(self):
        # Arrange
        target = 'sample.fixture.BehaviorTest'
        # Act
        cases = self.run_suite('--tests', target)
        # Assert
        self.assertCountEqual([case.get('name') for case in cases], [
            'missingNameUsesFallback', 'saveOpensReceipt', 'repositoryReturnsSuppliedMapping'])

    def test_mixed_suite(self):
        # Arrange
        expected = ['BehaviorTest'] * 3 + ['ShippingTest'] * 3
        # Act
        cases = self.run_suite()
        # Assert
        self.assertCountEqual([case.get('classname').split('.')[-1] for case in cases], expected)

    def test_only_mapper_fails_and_recovers(self):
        # Arrange
        original = self.source.read_text()
        self.source.write_text(original.replace('?: "Unknown"', '?: "Broken"'))
        # Act
        broken = self.run_suite(failing=True)
        self.source.write_text(original)
        restored = self.run_suite()
        # Assert
        self.assertEqual(len(broken), 6)
        self.assertEqual([case.get('name') for case in broken if case.find('failure') is not None],
                         ['missingNameUsesFallback'])
        self.assertEqual(len(restored), 6)
        self.assertFalse(any(case.find('failure') is not None for case in restored))


if __name__ == '__main__':
    unittest.main()
