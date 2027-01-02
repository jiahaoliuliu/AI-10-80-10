"""Integration checks with disposable Git histories. No provider or network access."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/review-pr-locally/scripts/compare.py'


@unittest.skipUnless(shutil.which('git'), 'Git is unavailable')
class LocalReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env.update(HOME=str(self.root), GIT_CONFIG_NOSYSTEM='1',
                        GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL='file')
        self.git('init', '-q', '-b', 'base')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.invalid')
        self.base = self.commit('file', 'baseline')
        probe = subprocess.run(['git', '--no-lazy-fetch', 'version'], env=self.env,
                               capture_output=True)
        if probe.returncode:
            self.skipTest('Git lacks --no-lazy-fetch')

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo,
                                       env=self.env, text=True).strip()

    def commit(self, path, text):
        (self.repo / path).write_text(text)
        self.git('add', '--', path)
        self.git('commit', '-qm', 'fixture')
        return self.git('rev-parse', 'HEAD')

    def compare(self, base, head, repo=None, error=False):
        result = subprocess.run([sys.executable, str(SCRIPT), str(repo or self.repo),
                                 base, head], env=self.env, capture_output=True, text=True)
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')
            self.assertIn('Inventory unavailable', result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_remote_head_excludes_local_fixes_and_preserves_workspace(self):
        # Arrange
        head = self.commit('file', 'regression')
        self.commit('local-fix', 'unpublished')
        self.git('switch', '--detach', '-q')
        (self.repo / 'file').write_text('staged')
        self.git('add', 'file')
        (self.repo / 'file').write_text('unstaged')
        (self.repo / 'other').write_text('untracked')
        before = self.git('status', '--porcelain', '-b')
        index = (self.repo / '.git/index').read_bytes()
        # Act
        result = self.compare(self.base, head)
        # Assert
        self.assertEqual([f['path'] for f in result['changes']], ['file'])
        self.assertEqual(result['head'], head)
        self.assertEqual(index, (self.repo / '.git/index').read_bytes())
        self.assertEqual(before, self.git('status', '--porcelain', '-b'))
        self.assertEqual(self.git('show', ':file'), 'staged')
        self.assertEqual((self.repo / 'file').read_text(), 'unstaged')
        self.assertEqual((self.repo / 'other').read_text(), 'untracked')

    def test_target_moves_and_stack_edits_parent_file(self):
        # Arrange
        parent = self.commit('shared', 'parent')
        self.commit('shared', 'child')
        head = self.commit('child', 'extra')
        self.git('switch', '-qc', 'target', self.base)
        target = self.commit('target-only', 'unrelated')
        # Act
        full = self.compare(target, head)
        child = self.compare(parent, head)
        # Assert
        self.assertEqual(full['merge_base'], self.base)
        self.assertEqual(child['merge_base'], parent)
        self.assertEqual({f['path']: f['status'] for f in full['changes']},
                         {'child': 'A', 'shared': 'A'})
        self.assertEqual({f['path']: f['status'] for f in child['changes']},
                         {'child': 'A', 'shared': 'M'})

    def test_rename_deletion_and_binary(self):
        # Arrange
        target = self.commit('obsolete', 'old')
        self.git('mv', 'file', 'new name')
        self.git('rm', '-q', 'obsolete')
        self.git('update-index', '--add', '--cacheinfo', '160000,' + self.base + ',library')
        self.git('update-index', '--chmod=+x', 'new name')
        head = self.commit('binary', 'data\x00')
        # Act
        result = self.compare(target, head)
        # Assert
        files = {f['path']: f for f in result['changes']}
        self.assertEqual(result['count'], 4)
        self.assertEqual(files['library']['new_mode'], '160000')
        self.assertEqual(files['new name']['new_mode'], '100755')
        self.assertEqual(files['new name']['old_path'], 'file')
        self.assertEqual(files['obsolete']['status'], 'D')
        self.assertEqual(files['binary']['status'], 'A')

    def test_shallow_history(self):
        # Arrange
        head = self.commit('new', 'change')
        clone = self.root / 'shallow'
        self.git('clone', '-q', '--depth=1', self.repo.as_uri(), str(clone))
        # Act and assert
        self.compare(head, head, repo=clone, error=True)

    def test_refuses_unrelated_or_unpinned_inputs(self):
        # Arrange
        self.git('switch', '--orphan', 'orphan', '-q')
        head = self.commit('new', 'separate')
        # Act and assert
        for target in [self.base, 'HEAD', '--help', '0' * len(head)]:
            with self.subTest(target=target):
                self.compare(target, head, error=True)

    def test_existing_linked_worktree_untouched(self):
        # Arrange
        head = self.commit('added', 'candidate')
        tree = self.root / 'other'
        self.git('worktree', 'add', '-q', '--detach', str(tree), self.base)
        (tree / 'file').write_text('local edit')
        before = self.git('worktree', 'list', '--porcelain')
        # Act
        result = self.compare(self.base, head, repo=tree)
        # Assert
        self.assertEqual(result['count'], 1)
        self.assertEqual((tree / 'file').read_text(), 'local edit')
        self.assertEqual(self.git('worktree', 'list', '--porcelain'), before)

    def test_multiple_merge_bases(self):
        # Arrange two independent merges with the same parents.
        tree = self.git('write-tree')
        def node(name, *parents):
            args = [arg for parent in parents for arg in ('-p', parent)]
            return self.git('commit-tree', tree, '-m', name, *args)
        a, b = node('a', self.base), node('b', self.base)
        left, right = node('left', a, b), node('right', b, a)
        # Act and assert
        self.assertEqual(set(self.git('merge-base', '--all', left, right).splitlines()), {a, b})
        self.compare(left, right, error=True)

    def test_clean_then_unexpected_worktree_output(self):
        # Arrange
        head = self.commit('added', 'candidate')
        tree = self.root / 'temporary'
        self.git('worktree', 'add', '-q', '--detach', str(tree), head)
        before = self.git('worktree', 'list', '--porcelain')
        # Act
        clean = self.compare(self.base, head, repo=tree)
        output = tree / 'unexpected'
        output.write_text('preserve')
        dirty = self.compare(self.base, head, repo=tree)
        # Assert
        self.assertEqual(clean, dirty)
        self.assertEqual(output.read_text(), 'preserve')
        self.assertEqual(self.git('worktree', 'list', '--porcelain'), before)

    def test_resume_after_target_and_head_move(self):
        # Arrange
        inherited = self.commit('shared', 'parent')
        first = self.commit('client', 'old')
        second = self.commit('client', 'new')
        # Act
        old = self.compare(self.base, first)
        new = self.compare(inherited, second)
        # Assert
        self.assertEqual({c['path'] for c in old['changes']}, {'shared', 'client'})
        self.assertEqual([c['path'] for c in new['changes']], ['client'])
        self.assertEqual(new['merge_base'], inherited)
        self.assertNotEqual(old['head'], new['head'])
