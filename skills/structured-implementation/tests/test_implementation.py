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
    def test_coverage_and_pending_checks(self):
        request = (ROOT / 'examples/input.md').read_text(encoding='utf-8')
        report = (ROOT / 'examples/output.md').read_text(encoding='utf-8')
        base, variant = report.split('## Separate variant')
        criteria = set(re.findall(r'AC[0-9]+', request))
        self.assertEqual(criteria, {'AC1', 'AC2', 'AC3'})
        self.assertCountEqual(re.findall(r'^\| (AC[0-9]+) ', base, re.M), criteria)
        self.assertIn('integration test pending', base)
        self.assertIn('run all unit tests locally', base)
        self.assertIn('No PR was created', base)
        self.assertNotIn('/pull/', report)
        self.assertIn('continuity as unverified', variant)
        self.assertNotIn('Clear the test search', variant)

    def test_handoff_matches_commit_and_push(self):
        report = (ROOT / 'examples/output.md').read_text()
        revision = re.search(r'^- `([a-f0-9]{7,40})` — .+?\. Pushed and verified', report, re.M)
        self.assertIsNotNone(revision)
        self.assertIn('debug build at `' + revision[1] + '`', report)
        self.assertIn('Local UI execution was skipped', report)

    def test_step_boundary(self):
        skill = (ROOT / 'SKILL.md').read_text()
        self.assertIn('Only Step 6 may create or reuse a draft', skill)
        self.assertIn('Do not create or update a PR', skill)
        for action in ['create-pull-request', 'manage-pr-visual-evidence', 'manual-test-plan']:
            self.assertNotIn(action, skill)

    def test_test_timing_examples(self):
        report = (ROOT / 'examples/output.md').read_text()
        bug, variants = report.split('## Independent handoffs')
        routine, migration = variants.split('**High-risk change.**')
        self.assertIn('regression failed before the fix', bug)
        self.assertIn('existing display test passed', routine)
        self.assertIn('No new helper tests', routine)
        self.assertIn('survived migration and restart', migration)
        self.assertIn('passed before commit', migration)
        self.assertIn('Step 5', migration)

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
