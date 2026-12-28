import re
import unittest
from pathlib import Path

from favorites_loading import FavoritesLoading, Frame

ROOT = Path(__file__).resolve().parents[1]


class ShimmerTests(unittest.TestCase):
    def setUp(self):
        self.render = FavoritesLoading().render

    def test_initial_shared_timing_and_status(self):
        self.assertEqual(self.render('initial'), Frame('loading', ('row',) * 3, 1, True))
        self.assertFalse(self.render('initial').announce)

    def test_refresh_and_partial_loading(self):
        self.render('success')
        self.assertEqual(self.render('refresh'), Frame('list', (), 0, False))
        self.assertEqual(self.render('image'), Frame('list', ('image',), 1, True))

    def test_page_failure_and_retry(self):
        page = self.render('page')
        self.assertEqual(page, Frame('list', ('footer',), 1, True))
        self.assertEqual(self.render('page_error'), Frame('list_with_retry', (), 0, False))
        self.assertEqual(self.render('page'), page)

    def test_terminal_states(self):
        for state, expected in [('success', 'list'), ('empty', 'empty'), ('error', 'retry')]:
            with self.subTest(state=state):
                self.assertTrue(self.render('initial').announce)
                self.assertEqual(self.render(state), Frame(expected, (), 0, False))

    def test_reduced_motion_preserves_geometry(self):
        normal = self.render('initial')
        static = self.render('initial', motion=False)
        self.assertEqual(static, normal._replace(clocks=0, announce=False))

    def test_inactive_and_resume(self):
        self.render('initial')
        self.assertEqual(self.render('initial', active=False).clocks, 0)
        self.assertEqual(self.render('initial').clocks, 1)
        self.render('success', active=False)
        self.assertEqual(self.render('success').clocks, 0)

    def test_rollback_and_late_result(self):
        self.render('initial')
        for state in ('initial', 'page', 'image', 'error', 'success'):
            self.assertEqual(self.render(state, enabled=False), Frame('fallback', (), 0, False))
        self.assertEqual(self.render('success').content, 'list')

    def test_links_and_criteria(self):
        for file in ROOT.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                self.assertTrue((file.parent / target).is_file(), target)
        for name in ('input', 'output'):
            content = (ROOT / f'examples/{name}.md').read_text(encoding='utf-8')
            self.assertEqual(set(re.findall(r'AC\d+', content)), {'AC1', 'AC2', 'AC3', 'AC4', 'AC5'})
