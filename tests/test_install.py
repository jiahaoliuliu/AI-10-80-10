"""Black-box CLI tests. All writable destinations are inside a private sandbox."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIRST_TEN = {'onboard-me', 'loop-me-in', 'grill-me', 'create-jira-ticket',
          'update-jira-ticket', 'start-jira-task', 'structured-planning',
          'rfc-review', 'grill-with-docs'}
MIDDLE_EIGHTY = {'manage-pr-visual-evidence', 'diagnose-ci-failure', 'monitor-pr-ci', 'update-existing-pr', 'create-pull-request', 'create-pull-request-description', 'structured-pull-request',
                 'android-integration-test-generator', 'android-manual-test-plan', 'manual-test-plan', 'android-ui-test-generator', 'android-unit-test-generator', 'ui-test-generator', 'integration-test-generator', 'unit-test-generator', 'structured-testing', 'structured-implementation', 'android-feature-scaffolder', 'feature-toggle-implementer',
                 'create-loading-shimmer', 'android-business-component', 'mvi-viewmodel-refactorer',
                 'fully-composable-screen-migrator', 'android-navigation-args-migrator'}
FINAL_TEN = {'structured-review', 'android-code-review', 'review-pr-locally', 'review-code-changes',
             'review-test-coverage', 'android-test-coverage-review',
             'review-ui-changes', 'android-ui-review', 'review-code-ownership', 'structured-review-request',
             'structured-review-feedback', 'monitor-pr-feedback', 'analyze-pr-feedback',
             'address-pr-feedback', 'create-stacked-pr', 'reply-to-pr-comments',
             'resolve-pr-conflicts'}
SKILLS = FIRST_TEN | MIDDLE_EIGHTY | FINAL_TEN


def contents(folder):
    return {f.relative_to(folder): f.read_bytes() for f in folder.rglob('*') if f.is_file()}


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / 'user'
        self.project = self.root / 'project'
        self.home.mkdir()
        self.project.mkdir()
        self.script = ROOT / 'install.py'
        self.codex = self.home / '.agents/skills'
        self.claude = self.home / '.claude/skills'
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        PATH='', PYTHONDONTWRITEBYTECODE='1')
        for k in ['CODEX_HOME', 'CLAUDE_CONFIG_DIR', 'PYTHONPATH']:
            self.env.pop(k, None)

    def cli(self, *args, answer='', code=0):
        result = subprocess.run([sys.executable, str(self.script), *args], input=answer,
                                text=True, capture_output=True, env=self.env,
                                cwd=self.project, timeout=15)
        log = result.stdout + result.stderr
        self.assertEqual(result.returncode, code, log)
        self.assertNotIn('Traceback', log)
        return log

    def fixture(self):
        folder = self.root / 'fixture'
        folder.mkdir()
        self.script = folder / 'install.py'
        shutil.copy(ROOT / 'install.py', self.script)
        shutil.copytree(ROOT / 'installer', folder / 'installer')
        for name in SKILLS:
            shutil.copytree(ROOT / 'skills' / name, folder / 'skills' / name)
        self.catalog = folder / 'catalog.json'
        self.data = json.loads((ROOT / 'catalog.json').read_text())
        self.entries = {e['name']: e for e in self.data['skills']}

    def save(self):
        self.catalog.write_text(json.dumps(self.data))

    def test_complete_skills(self):
        self.cli('--all', '--agent', 'codex', '--yes')
        self.assertEqual({x.name for x in self.codex.iterdir()}, SKILLS)
        for n in SKILLS:
            self.assertEqual(contents(ROOT / 'skills' / n), contents(self.codex / n))
        log = self.cli('--all', '--agent', 'codex', '--yes', '--force')
        self.assertEqual(log.count('identical'), len(SKILLS))
        self.assertFalse((self.home / '.agents/skill-backups').exists())

    def test_stage_and_multiple_agents(self):
        (self.home / '.codex').mkdir()
        (self.home / '.claude').mkdir()
        self.cli('--stage', 'first-10', '--agent', 'all', '--yes')
        for d in [self.codex, self.claude]:
            self.assertEqual({x.name for x in d.iterdir()}, FIRST_TEN)

    def test_dry_run_no_writes(self):
        before = list(self.root.rglob('*'))
        log = self.cli('--all', '--agent', 'claude-code', '--dry-run')
        self.assertIn('Git', log)
        self.assertIn('Jira', log)
        self.assertEqual(before, list(self.root.rglob('*')))

    def test_local(self):
        self.cli('grill-me', 'loop-me-in', '--agent', 'codex', '--local', '--yes')
        self.assertTrue((self.project / '.agents/skills/grill-me/LICENSE').exists())
        self.assertFalse(self.codex.exists())

    def test_detection_and_cancel(self):
        self.cli('--all', '--yes', code=2)
        (self.home / '.codex').mkdir()
        self.cli('grill-me', answer='n\n')
        self.assertFalse(self.codex.exists())
        (self.home / '.claude').mkdir()
        self.cli('--all', '--yes', code=2)
        self.cli('grill-me', answer='claude-code\ny\n')
        self.assertTrue((self.claude / 'grill-me/LICENSE').exists())

    def test_existing_codex_conflict_and_backup(self):
        dest = self.home / '.codex/skills/grill-me'
        dest.mkdir(parents=True)
        (dest / 'SKILL.md').write_text('custom')
        (dest / 'notes').write_text('keep')
        old = contents(dest)
        args = ['grill-me', '--yes']
        self.assertIn('conflict', self.cli(*args))
        self.assertEqual(contents(dest), old)
        self.assertIn('notes', self.cli(*args, '--force', '--dry-run'))
        self.assertEqual(contents(dest), old)
        self.cli(*args, '--force')
        self.assertEqual(contents(dest), contents(ROOT / 'skills/grill-me'))
        backups = list((self.home / '.codex/skill-backups').rglob('notes'))
        self.assertEqual(len(backups), 1)
        self.assertEqual(contents(backups[0].parent), old)
        self.assertFalse(self.codex.exists())

    def test_interactive_conflict(self):
        dest = self.codex / 'onboard-me'
        dest.mkdir(parents=True)
        (dest / 'SKILL.md').write_text('old')
        args = ['onboard-me', '--agent', 'codex']
        self.cli(*args, answer='n\n')
        self.assertEqual((dest / 'SKILL.md').read_text(), 'old')
        self.cli(*args, answer='y\ny\n')
        self.assertTrue((dest / 'README.md').exists())

    def test_required_optional_and_experimental(self):
        self.fixture()
        self.entries['onboard-me']['dependencies']['required'] = ['grill-me']
        self.entries['grill-me']['status'] = 'experimental'
        self.save()
        args = ['onboard-me', '--agent', 'codex', '--yes']
        self.assertIn('experimental', self.cli(*args, code=2))
        self.assertFalse(self.codex.exists())
        self.cli(*args, '--include-experimental')
        self.assertTrue((self.codex / 'grill-me/LICENSE').exists())
        self.assertIn('required', self.cli(*args, '--include-experimental','--dry-run'))

    def test_optional_selection(self):
        self.fixture()
        self.entries['onboard-me']['dependencies']['optional'] = ['loop-me-in']
        self.save()
        self.cli('onboard-me', '--agent', 'codex', answer='y\ny\n')
        self.assertTrue((self.codex / 'loop-me-in/SKILL.md').exists())

    def test_cycle_unknown_and_unsafe_names(self):
        self.fixture()
        for bad in ['onboard-me', 'does-not-exist', '../outside']:
            self.entries['onboard-me']['dependencies']['required'] = [bad]
            self.save()
            self.cli('--all', '--agent', 'codex', '--yes', code=2)
        self.assertFalse(self.codex.exists())

    def test_unsupported_agent_and_unknown_skill(self):
        self.fixture()
        self.entries['onboard-me']['agents'] = ['claude-code']
        self.save()
        for name in ['onboard-me', '../outside', 'unknown']:
            self.cli(name, '--agent', 'codex', '--yes', code=2)
        self.assertFalse(self.codex.exists())

    def test_symlink_protection(self):
        self.codex.mkdir(parents=True)
        try:
            (self.codex / 'grill-me').symlink_to(self.project, target_is_directory=True)
        except OSError:
            self.skipTest('No symlink permission')
        self.cli('grill-me', '--agent', 'codex', '--yes', '--force', code=2)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_skipped_required_conflict_blocks_dependent(self):
        self.fixture()
        self.entries['onboard-me']['dependencies']['required'] = ['grill-me']
        self.save()
        (self.codex / 'grill-me').mkdir(parents=True)
        log = self.cli('onboard-me', '--agent', 'codex', '--yes')
        self.assertIn('Blocked', log)
        self.assertFalse((self.codex / 'onboard-me').exists())

    def test_catalog_and_experimental_filter(self):
        self.fixture()
        self.entries['grill-me']['status'] = 'experimental'
        self.save()
        self.assertIn('[grill-me](skills/grill-me/README.md)', self.cli('--markdown'))
        self.cli('--all', '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, SKILLS - {'grill-me'})

    def test_bad_metadata_stops_batch(self):
        self.fixture()
        self.save()
        (self.catalog.parent / 'skills/start-jira-task/SKILL.md').write_text('invalid')
        self.cli('--all', '--agent', 'codex', '--yes', code=2)
        self.assertFalse(self.codex.exists())

    def test_restore_on_failed_rename(self):
        from unittest.mock import patch
        from installer.installation import install, snapshot

        dest = self.codex / 'grill-me'
        dest.mkdir(parents=True)
        (dest / 'notes').write_text('preserve')
        src = ROOT / 'skills/grill-me'
        rename = Path.rename

        def fail_final(path, target):
            if target == dest and path.parent.parent == self.codex:
                raise OSError('simulated failure')
            return rename(path, target)

        with patch.object(Path, 'rename', fail_final), self.assertRaises(OSError):
            install(src, dest, snapshot(src, source=True), snapshot(dest))
        self.assertEqual(contents(dest), {Path('notes'): b'preserve'})

    def test_planner_unattended_and_preview(self):
        args = ['structured-planning', '--agent', 'codex']
        preview = self.cli(*args, '--dry-run')
        for name in ('rfc-review', 'grill-with-docs'):
            self.assertIn('Optional for structured-planning: ' + name, preview)
        self.assertFalse(self.codex.exists())
        self.cli(*args, '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {'structured-planning'})

    def test_planner_independent_choices(self):
        for agent, folder, choice, name in [
            ('codex', self.codex, 'y\nn\ny\n', 'rfc-review'),
            ('claude-code', self.claude, 'n\ny\ny\n', 'grill-with-docs')
        ]:
            self.cli('structured-planning', '--agent', agent, answer=choice)
            self.assertEqual({p.name for p in folder.iterdir()}, {'structured-planning', name})

    def test_planner_both_choices_and_license(self):
        self.cli('structured-planning', '--agent', 'codex', answer='y\ny\ny\n')
        self.assertEqual({p.name for p in self.codex.iterdir()},
                         {'structured-planning', 'rfc-review', 'grill-with-docs'})
        for name in ['LICENSE', 'ADR-FORMAT.md', 'CONTEXT-FORMAT.md']:
            self.assertEqual((self.codex / 'grill-with-docs' / name).read_bytes(),
                             (ROOT / 'skills/grill-with-docs' / name).read_bytes())

    def test_review_optional_companion(self):
        # Arrange
        parent, child = 'structured-review', 'android-code-review'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='y\nn\nn\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='n\nn\nn\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent})

    def test_optional_local_review(self):
        # Arrange
        parent, child = 'structured-review', 'review-pr-locally'
        # Act
        log = self.cli(parent, '--agent', 'codex',
                       answer='n\ny\nn\nn\nn\nn\ny\n')
        self.cli(child, '--agent', 'claude-code', '--yes')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {child})
        for dest in (self.codex, self.claude):
            self.assertEqual(contents(dest / child), contents(ROOT / 'skills' / child))

    def test_optional_technical_review(self):
        # Arrange
        parent, child = 'structured-review', 'review-code-changes'
        # Act
        log = self.cli(parent, '--agent', 'codex',
                       answer='n\nn\ny\nn\nn\nn\ny\n')
        self.cli(child, '--agent', 'claude-code', '--yes')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {child})
        for dest in (self.codex, self.claude):
            self.assertEqual(contents(dest / child), contents(ROOT / 'skills' / child))

    def test_android_review_relationship(self):
        # Arrange
        parent, child = 'review-code-changes', 'android-code-review'
        # Act
        direct = self.cli(parent, '--agent', 'codex', answer='y\ny\n')
        grouped = self.cli('structured-review', '--agent', 'claude-code',
                           answer='y\nn\ny\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', direct)
        self.assertEqual(grouped.count(f'Include optional {child} for '), 1)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {'structured-review', parent, child})

    def test_optional_coverage_reviewers(self):
        # Arrange
        parent = 'structured-review'
        generic, android = 'review-test-coverage', 'android-test-coverage-review'
        # Act
        log = self.cli(parent, '--agent', 'codex',
                       answer='n\nn\nn\ny\ny\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {generic} for {parent}', log)
        self.assertIn(f'Include optional {android} for {generic}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, generic, android})
        for name in (generic, android):
            self.assertEqual(contents(self.codex / name), contents(ROOT / 'skills' / name))

    def test_coverage_reviewers_standalone(self):
        # Arrange
        for name in ('review-test-coverage', 'android-test-coverage-review'):
            with self.subTest(name=name):
                # Act
                self.cli(name, '--agent', 'claude-code', '--yes')
                # Assert
                self.assertEqual({p.name for p in self.claude.iterdir()}, {name})
                self.assertEqual(contents(self.claude / name), contents(ROOT / 'skills' / name))
                shutil.rmtree(self.claude / name)

    def test_optional_ui_reviewers(self):
        # Arrange
        parent, generic, android = 'structured-review', 'review-ui-changes', 'android-ui-review'
        # Act
        log = self.cli(parent, '--agent', 'codex',
                       answer='n\nn\nn\nn\ny\ny\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {generic} for {parent}', log)
        self.assertIn(f'Include optional {android} for {generic}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, generic, android})
        for name in (generic, android):
            self.assertEqual(contents(self.codex / name), contents(ROOT / 'skills' / name))

    def test_ui_reviewers_standalone(self):
        for name in ('review-ui-changes', 'android-ui-review'):
            with self.subTest(name=name):
                self.cli(name, '--agent', 'claude-code', '--yes')
                self.assertEqual({p.name for p in self.claude.iterdir()}, {name})
                self.assertEqual(contents(self.claude / name), contents(ROOT / 'skills' / name))
                shutil.rmtree(self.claude / name)

    def test_optional_ownership_review(self):
        # Arrange
        parent, child = 'structured-review', 'review-code-ownership'
        # Act
        log = self.cli(parent, '--agent', 'codex',
                       answer='n\nn\nn\nn\nn\ny\ny\n')
        self.cli(child, '--agent', 'claude-code', '--yes')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {child})
        for dest in (self.codex, self.claude):
            self.assertEqual(contents(dest / child), contents(ROOT / 'skills' / child))

    def test_android_review_independent(self):
        # Arrange
        child = 'android-code-review'
        # Act
        self.cli(child, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {child})
        self.assertEqual(contents(self.codex / child), contents(ROOT / 'skills' / child))

    def test_optional_feedback_monitor(self):
        self.check_feedback_companion('monitor-pr-feedback')

    def test_optional_feedback_analyzer(self):
        self.check_feedback_companion('analyze-pr-feedback')

    def test_optional_feedback_corrections(self):
        self.check_feedback_companion('address-pr-feedback')

    def test_optional_stacked_pr(self):
        self.check_feedback_companion('create-stacked-pr')

    def test_optional_feedback_replies(self):
        self.check_feedback_companion('reply-to-pr-comments')

    def test_optional_step9_conflict_resolution(self):
        self.check_feedback_companion('resolve-pr-conflicts')

    def test_optional_step6_conflict_resolution(self):
        self.check_feedback_companion('resolve-pr-conflicts', 'structured-pull-request')

    def check_feedback_companion(self, child, parent='structured-review-feedback'):
        # Arrange
        entries = json.loads((ROOT / 'catalog.json').read_text())['skills']
        by_name = {item['name']: item for item in entries}
        options = by_name[parent]['dependencies']['optional']
        answers = ''.join('y\n' if name == child else 'n\n' for name in options
                          if by_name[name]['status'] == 'approved')
        # Act
        log = self.cli(parent, '--agent', 'codex', answer=answers + 'y\n')
        self.cli(child, '--agent', 'claude-code', '--yes')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {child})
        for dest in (self.codex, self.claude):
            self.assertEqual(contents(dest / child), contents(ROOT / 'skills' / child))

    def test_final_stage_isolated(self):
        # Arrange
        options = ('--stage', 'final-10', '--yes')
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(*options, '--agent', agent)
        # Assert
        self.assertIn('final-10 · Step 7', self.cli('--list'))
        for dest in (self.codex, self.claude):
            self.assertEqual({p.name for p in dest.iterdir()}, FINAL_TEN)
            for name in FINAL_TEN:
                self.assertEqual(contents(dest / name), contents(ROOT / 'skills' / name))

    def test_middle_stage_isolated(self):
        for agent, directory in [('codex', self.codex), ('claude-code', self.claude)]:
            self.cli('--stage', 'middle-80', '--agent', agent, '--yes')
            self.assertEqual({p.name for p in directory.iterdir()}, MIDDLE_EIGHTY)
            for name in MIDDLE_EIGHTY:
                self.assertEqual(contents(directory / name), contents(ROOT / 'skills' / name))

    def test_implementation_standalone(self):
        name = 'structured-implementation'
        self.assertIn('middle-80 · Step 4', self.cli('--list'))
        self.assertIn(f'[{name}](skills/{name}/README.md)', self.cli('--markdown'))
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))

    def test_optional_pr_description(self):
        # Arrange
        parent, child = 'structured-pull-request', 'create-pull-request-description'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='y\nn\nn\nn\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='n\nn\nn\nn\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent})

    def test_optional_pr_creation(self):
        # Arrange
        parent, child = 'structured-pull-request', 'create-pull-request'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\ny\nn\nn\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='y\ny\nn\nn\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()},
                         {parent, child, 'create-pull-request-description'})

    def test_optional_pr_update(self):
        # Arrange
        parent, child = 'structured-pull-request', 'update-existing-pr'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\ny\nn\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='y\ny\ny\nn\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()},
                         {parent, child, 'create-pull-request-description', 'create-pull-request'})

    def test_optional_pr_monitor(self):
        # Arrange
        parent, child = 'structured-pull-request', 'monitor-pr-ci'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\nn\ny\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='y\ny\ny\nn\ny\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child} for {parent}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()},
                         {parent, child, 'create-pull-request-description',
                          'create-pull-request', 'update-existing-pr'})

    def test_optional_ci_diagnosis(self):
        # Arrange
        parent, monitor, child = 'structured-pull-request', 'monitor-pr-ci', 'diagnose-ci-failure'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\nn\ny\ny\nn\nn\ny\n')
        self.cli(monitor, '--agent', 'claude-code', answer='y\ny\n')
        # Assert
        self.assertEqual(log.count(f'Include optional {child} for '), 1)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, monitor, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {monitor, child})

    def test_optional_visual_evidence(self):
        # Arrange
        parent, updater, media = 'structured-pull-request', 'update-existing-pr', 'manage-pr-visual-evidence'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\ny\ny\nn\nn\nn\ny\n')
        self.cli(updater, '--agent', 'claude-code', answer='y\ny\n')
        # Assert
        self.assertEqual(log.count(f'Include optional {media} for '), 1)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, updater, media})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {updater, media})

    def test_visual_evidence_standalone(self):
        # Arrange
        name = 'manage-pr-visual-evidence'
        # Act
        self.cli(name, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))

    def test_ci_diagnosis_standalone(self):
        # Arrange
        name = 'diagnose-ci-failure'
        # Act
        self.cli(name, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))

    def test_pr_monitor_standalone(self):
        # Arrange
        name = 'monitor-pr-ci'
        # Act
        self.cli(name, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))

    def test_pr_update_standalone(self):
        # Arrange
        name = 'update-existing-pr'
        # Act
        self.cli(name, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))

    def test_pr_creation_standalone(self):
        # Arrange
        name = 'create-pull-request'
        # Act
        self.cli(name, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))

    def test_testing_standalone(self):
        name = 'structured-testing'
        entries = json.loads((ROOT / 'catalog.json').read_text())['skills']
        entry = next(item for item in entries if item['name'] == name)
        self.assertNotIn('gh', entry['tools'])
        self.assertEqual(entry['dependencies']['required'], [])
        listing = self.cli('--list')
        self.assertIn('middle-80 · Step 5', listing)
        self.assertIn(f'[{name}](skills/{name}/README.md)', self.cli('--markdown'))
        for agent, directory in [('codex', self.codex), ('claude-code', self.claude)]:
            self.cli(name, '--agent', agent, '--dry-run')
            self.assertFalse((directory / name).exists())
            self.cli(name, '--agent', agent, '--yes')
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))
            self.assertIn('identical', self.cli(name, '--agent', agent, '--dry-run'))

    def test_manual_plan_offered_last(self):
        # Arrange
        parent, child = 'structured-testing', 'manual-test-plan'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\nn\ny\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='n\nn\nn\nn\ny\n')
        # Assert
        for generator in ('unit', 'integration', 'ui'):
            self.assertLess(log.index(f'Include optional {generator}-test-generator'),
                            log.index(f'Include optional {child} for {parent}'))
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent})

    def test_android_manual_opt_in(self):
        # Arrange
        parent, child = 'manual-test-plan', 'android-manual-test-plan'
        # Act
        self.cli(child, '--agent', 'codex', '--yes')
        self.cli(parent, '--agent', 'claude-code', answer='y\ny\n')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent, child})

    def test_standalone_manual_plan(self):
        # Arrange
        name = 'manual-test-plan'
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(name, '--agent', agent, '--yes')
        # Assert
        for directory in (self.codex, self.claude):
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))

    def test_optional_unit_generator(self):
        # Arrange
        parent, child = 'structured-testing', 'unit-test-generator'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='y\nn\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='n\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent})

    def test_optional_integration_generator(self):
        # Arrange
        parent, child = 'structured-testing', 'integration-test-generator'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\ny\nn\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='y\nn\ny\nn\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent, child, 'unit-test-generator'})

    def test_optional_ui_generator(self):
        # Arrange
        parent, child = 'structured-testing', 'ui-test-generator'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\ny\nn\nn\ny\n')
        self.cli(parent, '--agent', 'claude-code', answer='y\nn\ny\nn\ny\nn\nn\ny\n')
        # Assert
        self.assertIn(f'Include optional {child}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, child})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent, child, 'unit-test-generator', 'integration-test-generator'})

    def test_nested_android_ui_generator(self):
        # Arrange
        parent, ui, android = 'structured-testing', 'ui-test-generator', 'android-ui-test-generator'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='n\nn\ny\ny\nn\ny\n')
        self.cli(ui, '--agent', 'claude-code', answer='y\ny\n')
        # Assert
        self.assertIn(f'Include optional {android} for {ui}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, ui, android})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {ui, android})

    def test_standalone_android_ui_generator(self):
        # Arrange
        name = 'android-ui-test-generator'
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(name, '--agent', agent, '--yes')
        # Assert
        for directory in (self.codex, self.claude):
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))

    def test_nested_android_unit_generator(self):
        # Arrange
        parent, unit, android = 'structured-testing', 'unit-test-generator', 'android-unit-test-generator'
        # Act
        log = self.cli(parent, '--agent', 'codex', answer='y\ny\nn\nn\nn\ny\n')
        self.cli(unit, '--agent', 'claude-code', answer='y\ny\n')
        # Assert
        self.assertIn(f'Include optional {android} for {unit}', log)
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent, unit, android})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {unit, android})

    def test_standalone_android_unit_generator(self):
        # Arrange
        name = 'android-unit-test-generator'
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(name, '--agent', agent, '--yes')
        # Assert
        for directory in (self.codex, self.claude):
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))

    def test_standalone_ui_generator(self):
        # Arrange
        name = 'ui-test-generator'
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(name, '--agent', agent, '--yes')
        # Assert
        for directory in (self.codex, self.claude):
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))

    def test_android_integration_companion(self):
        # Arrange
        parent = 'integration-test-generator'
        child = 'android-integration-test-generator'
        # Act
        self.cli(parent, '--agent', 'codex', '--yes')
        self.cli(parent, '--agent', 'claude-code', answer='y\ny\n')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {parent})
        self.assertEqual({p.name for p in self.claude.iterdir()}, {parent, child})
        self.assertEqual(contents(ROOT / 'skills' / child), contents(self.claude / child))

    def test_android_integration_standalone(self):
        # Arrange
        name = 'android-integration-test-generator'
        # Act
        self.cli(name, '--agent', 'codex', '--yes')
        # Assert
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))

    def test_standalone_integration_generator(self):
        # Arrange
        name = 'integration-test-generator'
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(name, '--agent', agent, '--yes')
        # Assert
        for directory in (self.codex, self.claude):
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))

    def test_standalone_unit_generator(self):
        # Arrange
        name = 'unit-test-generator'
        # Act
        for agent in ('codex', 'claude-code'):
            self.cli(name, '--agent', agent, '--yes')
        # Assert
        for directory in (self.codex, self.claude):
            self.assertEqual({p.name for p in directory.iterdir()}, {name})
            self.assertEqual(contents(ROOT / 'skills' / name), contents(directory / name))

    def test_independent_implementation_options(self):
        parent = 'structured-implementation'
        options = ['android-feature-scaffolder', 'feature-toggle-implementer',
                   'create-loading-shimmer', 'android-business-component', 'mvi-viewmodel-refactorer',
                   'fully-composable-screen-migrator', 'android-navigation-args-migrator']
        for index, selected in enumerate(options):
            agent, directory = [('codex', self.codex), ('claude-code', self.claude)][index % 2]
            choices = ['y' if name == selected else 'n' for name in options]
            if directory.exists():
                shutil.rmtree(directory)
            answers = '\n'.join(choices) + '\ny\n'
            log = self.cli(parent, '--agent', agent, answer=answers)
            self.assertTrue((directory / parent).exists())
            for name, choice in zip(options, choices):
                self.assertIn(f'Include optional {name}', log)
                self.assertEqual((directory / name).exists(), choice == 'y', name)

    def test_standalone_navigation_args(self):
        name = 'android-navigation-args-migrator'
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))

    def test_standalone_screen_migration(self):
        name = 'fully-composable-screen-migrator'
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))

    def test_standalone_mvi(self):
        name = 'mvi-viewmodel-refactorer'
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))

    def test_standalone_business_component(self):
        name = 'android-business-component'
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))

    def test_standalone_shimmer(self):
        name = 'create-loading-shimmer'
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))

    def test_standalone_scaffolder(self):
        name = 'android-feature-scaffolder'
        self.cli(name, '--agent', 'codex', '--yes')
        self.assertEqual({p.name for p in self.codex.iterdir()}, {name})
        self.assertEqual(contents(ROOT / 'skills' / name), contents(self.codex / name))
        self.assertIn('identical', self.cli(name, '--agent', 'codex', '--dry-run'))
