"""Offline examples and real test-runner observations, without a hosting account."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_criterion_coverage(self):
        request = (ROOT / 'examples/input.md').read_text(encoding='utf-8')
        report = (ROOT / 'examples/output.md').read_text(encoding='utf-8')
        criteria = set(re.findall(r'AC\d+', request))
        self.assertEqual(criteria, {'AC1', 'AC2', 'AC3'})
        self.assertCountEqual(re.findall(r'^\| (AC\d+) ', report, re.M), criteria)
        variants = report.split('## Variant ')
        self.assertEqual(len(variants), 5)
        for variant in variants:
            self.assertEqual(set(re.findall(r'AC\d+', variant)), criteria)

    def test_handoff_outcomes(self):
        # Arrange
        report = (ROOT / 'examples/output.md').read_text(encoding='utf-8')
        skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        # Act
        local, ready, blocked, failed, stale = report.split('## Variant ')
        # Assert
        for outcome, example in [('Local validation complete', local),
                                 ('Ready for Step 6', ready), ('Blocked', blocked),
                                 ('Failed', failed), ('Blocked', stale)]:
            self.assertIn(outcome, example.splitlines()[0])
            self.assertIn('**' + outcome + '**', skill)
        self.assertIn('AC1 is pending', ready)
        self.assertIn('verified remote tip', ready)
        self.assertIn('Never create or update a PR, monitor CI', skill)
        self.assertNotIn('Ready for structured review', skill)
        self.assertNotIn('https://', report)

    def test_mixed_suite_counts_each_behavior_once(self):
        # Arrange
        report = (ROOT / 'examples/mixed-suite.md').read_text(encoding='utf-8')
        # Act
        rows = [tuple(cell.strip() for cell in line.split('|')[1:-1])
                for line in report.splitlines() if line.startswith('| ')][2:]
        # Assert
        self.assertEqual(len({case for case, *_ in rows}), 3)
        self.assertCountEqual([(level, runtime, result) for _, level, runtime, result in rows],
                              [('Unit', 'JVM', 'Passed'), ('Integration', 'JVM', 'Passed'),
                               ('UI', 'Robolectric API 31', 'Passed')])
        self.assertIn(f'**Total** {len(rows)} distinct local cases', report)

    def test_local_links(self):
        for page in ROOT.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')):
                if not target.startswith('https://'):
                    self.assertTrue((page.parent / target).is_file(), target)


MODEL = """
class Favorites:
    def __init__(self):
        self.enabled = False
        self.pending = set()
        self.requests = []
        self.saved = set()

    def tap(self, item):
        if self.enabled is True and item not in self.pending:
            self.pending.add(item)
            self.requests.append(item)

    def confirm(self, item):
        self.pending.remove(item)
        self.saved.add(item)

    def visible(self):
        return self.saved.copy() if self.enabled is True else set()
"""

CASES = """
import unittest
from favorites import Favorites

class Flow(unittest.TestCase):
    def setUp(self):
        self.f = Favorites()
        self.f.enabled = True

    def test_duplicate(self):
        self.f.tap('a')
        self.f.tap('a')
        self.assertEqual(self.f.requests, ['a'])

    def test_rollback(self):
        self.f.tap('a')
        self.f.confirm('a')
        for decision in (False, None):
            self.f.enabled = decision
            self.f.tap('b')
            self.assertEqual(self.f.visible(), set())
            self.assertEqual(self.f.requests, ['a'])
        self.f.enabled = True
        self.assertEqual(self.f.visible(), {'a'})
"""


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.model = self.work / 'favorites.py'
        self.model.write_text(MODEL)
        (self.work / 'test_flow.py').write_text(CASES)

    def run_suite(self, *args):
        return subprocess.run([sys.executable, '-B', '-E', '-s', '-m', 'unittest', *args],
                              cwd=self.work, capture_output=True, text=True, timeout=15)

    def test_regression_then_fix(self):
        self.model.write_text(MODEL.replace(' and item not in self.pending', ''))
        failed = self.run_suite()
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn('FAIL: test_duplicate', failed.stderr)
        self.model.write_text(MODEL)
        fixed = self.run_suite()
        self.assertEqual(fixed.returncode, 0, fixed.stderr)
        self.assertIn('Ran 2 tests', fixed.stderr)

    def test_focused_pass_does_not_cover_rollback(self):
        self.model.write_text(MODEL.replace('self.saved.add(item)', 'self.saved.clear()'))
        self.assertEqual(self.run_suite('test_flow.Flow.test_duplicate').returncode, 0)
        full = self.run_suite()
        self.assertNotEqual(full.returncode, 0)
        self.assertIn('FAIL: test_rollback', full.stderr)

    def test_empty_discovery_is_distinct_from_passing_tests(self):
        empty = self.run_suite('discover', '-p', 'missing_*.py')
        self.assertIn('Ran 0 tests', empty.stderr)

    def test_skipped_test_is_visible_in_summary(self):
        (self.work / 'test_flow.py').write_text(CASES.replace(
            '    def test_duplicate', "    @unittest.skip('missing runner')\n    def test_duplicate"))
        self.assertIn('skipped=1', self.run_suite().stderr)

    @unittest.skipUnless(shutil.which('git'), 'Requires Git')
    def test_changed_tree_invalidates_evidence(self):
        env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1',
                   GIT_TERMINAL_PROMPT='0')

        def git(*args):
            return subprocess.check_output(['git', *args], cwd=self.work, env=env,
                                           text=True, timeout=15).strip()

        git('init', '-q')
        git('config', 'user.name', 'Local fixture')
        git('config', 'user.email', 'fixture@example.invalid')
        git('add', 'favorites.py', 'test_flow.py')
        git('commit', '-qm', 'Initial implementation')
        revision = git('rev-parse', 'HEAD')
        self.assertEqual(self.run_suite().returncode, 0)
        self.assertFalse(git('status', '--porcelain'))
        self.model.write_text(MODEL.replace(' and item not in self.pending', ''))
        self.assertEqual(git('rev-parse', 'HEAD'), revision)
        self.assertTrue(git('status', '--porcelain'))
        self.assertNotEqual(self.run_suite().returncode, 0)
        self.assertFalse(git('remote'))

    @unittest.skipUnless(shutil.which('git'), 'Requires Git')
    def test_remote_change_after_validation(self):
        # Arrange a local bare remote with two different revisions.
        env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1',
                   GIT_AUTHOR_NAME='Fixture', GIT_COMMITTER_NAME='Fixture',
                   GIT_AUTHOR_EMAIL='test@example.invalid',
                   GIT_COMMITTER_EMAIL='test@example.invalid')

        def git(*args):
            return subprocess.check_output(['git', *args], cwd=self.work, env=env,
                                           text=True, timeout=15).strip()

        git('init', '-q')
        git('add', 'favorites.py', 'test_flow.py')
        git('commit', '-qm', 'Tested revision')
        tested = git('rev-parse', 'HEAD')
        git('clone', '-q', '--bare', '.', 'remote.git')
        result = self.run_suite()
        initial = git('ls-remote', 'remote.git', 'HEAD').split()[0]
        # Act
        tree = git('rev-parse', 'HEAD^{tree}')
        other = git('--git-dir=remote.git', 'commit-tree', tree, '-p', tested, '-m', 'Other work')
        git('--git-dir=remote.git', 'update-ref', 'HEAD', other, tested)
        current = git('ls-remote', 'remote.git', 'HEAD').split()[0]
        # Assert
        self.assertEqual(result.returncode, 0)
        self.assertEqual(initial, tested)
        self.assertNotEqual(current, tested)
        self.assertEqual(git('rev-parse', 'HEAD'), tested)


if __name__ == '__main__':
    unittest.main()
