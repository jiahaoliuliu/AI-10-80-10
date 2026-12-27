"""Offline checks for the example and local Git mechanics, without invoking an agent."""
from pathlib import Path
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ExampleTests(unittest.TestCase):
    def test_coverage_and_manual_scope(self):
        request = (ROOT / 'examples/input.md').read_text(encoding='utf-8')
        report = (ROOT / 'examples/output.md').read_text(encoding='utf-8')
        base, variant = report.split('## Separate variant')
        criteria = set(re.findall(r'AC[0-9]+', request))
        self.assertEqual(criteria, {'AC1', 'AC2', 'AC3'})
        self.assertCountEqual(re.findall(r'^\| (AC[0-9]+) ', base, re.M), criteria)
        self.assertNotIn('human observation', base)
        self.assertIn('Resume T3 on the CI device', base)
        self.assertIn('AC1 · Pending human observation', variant)
        self.assertIn('Clear the test search', variant)

    def test_resource_links(self):
        for file in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                if not link.startswith('https://'):
                    self.assertTrue((file.parent / link).is_file(), link)


@unittest.skipUnless(shutil.which('git'), 'Requires Git')
class LocalDelivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1',
                        GIT_TERMINAL_PROMPT='0')
        self.git('init', '-q')
        self.git('config', 'user.name', 'Local fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('checkout', '-qb', 'task/demo-42')
        self.assertEqual(self.git('remote'), '')

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo, env=self.env,
                                       text=True, timeout=10).strip()

    def test_local_commits_preserve_unrelated_staging(self):
        (self.repo / 'notes').write_text('unrelated')
        self.git('add', 'notes')
        for change in ['filter', 'availability']:
            (self.repo / change).write_text(change)
            self.git('add', change)
            self.git('commit', '-qm', change, '--only', '--', change)
            self.assertEqual(self.git('diff', '--cached', '--name-only'), 'notes')
            self.assertEqual(self.git('show', '--format=', '--name-only', 'HEAD'), change)
        self.assertEqual(self.git('rev-list', '--count', 'HEAD'), '2')
        self.assertEqual(self.git('remote'), '')


if __name__ == '__main__':
    unittest.main()
