"""Exercise the sample through the JVM runner without an emulator."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET


class RobolectricTests(unittest.TestCase):
    def test_premium_access_after_recreation(self):
        # Arrange
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = shutil.copytree(Path(__file__).parent / 'fixture', Path(temp.name) / 'app',
                               ignore=shutil.ignore_patterns('build', '.gradle', 'local.properties'))
        target = 'sample.dashboard.DashboardRecreationTest'
        method = 'premiumAccessSurvivesRecreation'
        task = 'testDebugUnitTest'

        # Act
        subprocess.run(['gradle', task, '--tests', target + '.' + method],
                       cwd=root, check=True, timeout=360)

        # Assert
        report = root / 'build/test-results' / task / ('TEST-' + target + '.xml')
        cases = ET.parse(report).findall('testcase')
        self.assertEqual([(c.get('classname'), c.get('name')) for c in cases], [(target, method)])
        for outcome in ('skipped', 'failure', 'error'):
            self.assertIsNone(cases[0].find(outcome))


if __name__ == '__main__':
    unittest.main()
