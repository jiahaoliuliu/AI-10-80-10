import re
import unittest
from pathlib import Path
from unittest.mock import Mock

from favorites import Favorites

ROOT = Path(__file__).resolve().parents[1]


class ToggleTests(unittest.TestCase):
    def setUp(self):
        self.provider = Mock(return_value=True)
        self.app = Favorites(self.provider)
        self.app.saved['a'] = ['Cafe']

    def check_off(self, account='a'):
        before = self.app.sync_requests.copy()
        self.assertFalse(self.app.button_visible(account))
        self.assertEqual(self.app.open_link(account), ('Home', []))
        self.app.scheduled_sync(account)
        self.assertEqual(self.app.sync_requests, before)

    def test_enabled(self):
        self.assertTrue(self.app.button_visible('a'))
        self.assertEqual(self.app.open_link('a'), ('Favorites', ['Cafe']))
        self.app.scheduled_sync('a')
        self.assertEqual(self.app.sync_requests, ['a'])
        self.provider.assert_called_with('a', 'FAVORITES_ENABLED')

    def test_disabled_and_invalid(self):
        for value in (False, None, 1, 0, 'true', 'false', 'control', {'enabled': True}):
            with self.subTest(value=value):
                self.provider.return_value = value
                self.check_off()

    def test_offline_after_enabled(self):
        self.assertTrue(self.app.button_visible('a'))
        self.provider.side_effect = ConnectionError
        self.check_off()

    def test_switch_account(self):
        self.provider.side_effect = lambda account, key: account == 'a'
        self.assertTrue(self.app.button_visible('a'))
        self.check_off('b')

    def test_rollback_and_restore(self):
        original = self.app.open_link('a')
        self.provider.return_value = False
        self.check_off()
        self.provider.return_value = True
        self.assertEqual(self.app.open_link('a'), original)

    def test_links_and_criteria(self):
        for file in ROOT.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', file.read_text()):
                self.assertTrue((file.parent / target).is_file(), target)
        for name in ('input', 'output'):
            content = (ROOT / f'examples/{name}.md').read_text()
            self.assertEqual(set(re.findall(r'AC[0-9]+', content)), {'AC1', 'AC2', 'AC3', 'AC4'})
