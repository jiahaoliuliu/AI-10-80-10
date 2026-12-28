import json
from pathlib import Path
import re
import unittest

from restaurant_card import RestaurantCard

ROOT = Path(__file__).resolve().parents[1]
REQUEST = (ROOT / 'examples/input.md').read_text(encoding='utf-8')
DATA = json.loads(REQUEST.split('```json')[1].split('```')[0])


class CardTests(unittest.TestCase):
    def setUp(self):
        self.card = RestaurantCard(DATA, enabled=True)

    def test_request_mapping(self):
        self.assertEqual((self.card.identity, self.card.name), ('r7', 'Garden Cafe'))
        self.assertEqual(self.card.tag_group, ('Free delivery',))

    def test_absent_tags(self):
        missing = {k: v for k, v in DATA.items() if k != 'tags'}
        for row in (missing, dict(DATA, tags=None), dict(DATA, tags=[])):
            self.assertIsNone(RestaurantCard(row).tag_group)

    def test_invalid_contract(self):
        for key, value in [('id', ''), ('name', None), ('saved', 1), ('saved', 'false'),
                           ('tags', 'offer'), ('tags', [False])]:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                RestaurantCard({**DATA, key: value})
        for key in ('id', 'name', 'saved'):
            with self.assertRaises(ValueError):
                RestaurantCard({k: v for k, v in DATA.items() if k != key})

    def test_independent_actions(self):
        self.assertEqual(self.card.tap('heart'), ('save', 'r7', True))
        self.assertEqual(self.card.tap('row'), ('details', 'r7'))
        self.assertIsNone(self.card.tap('unknown'))

    def test_failure_retry_and_duplicate_suppression(self):
        event = self.card.tap('heart')
        self.assertIsNone(self.card.tap('heart'))
        self.card.complete(False)
        self.assertFalse(self.card.saved)
        self.assertEqual(self.card.tap('heart'), event)
        self.card.complete(True)
        self.assertTrue(self.card.saved)

    def test_pending_removal(self):
        card = RestaurantCard(dict(DATA, saved=True), enabled=True)
        self.assertEqual(card.tap('heart'), ('save', 'r7', False))
        self.assertIsNone(card.tap('heart'))
        card.complete(True)
        self.assertFalse(card.saved)

    def test_disabled_by_default(self):
        card = RestaurantCard(DATA)
        self.assertFalse(card.heart_visible)
        self.assertIsNone(card.tap('heart'))
        self.assertEqual(card.tap('row'), ('details', 'r7'))

    def test_rollback_during_update(self):
        card = RestaurantCard(dict(DATA, saved=True), enabled=True)
        card.tap('heart')
        card.enabled = False
        card.complete(False)
        self.assertTrue(card.saved)
        self.assertFalse(card.heart_visible)
        self.assertIsNone(card.tap('heart'))
        self.assertEqual(card.tap('row'), ('details', 'r7'))
        card.enabled = True
        self.assertTrue(card.heart_visible)
        self.assertTrue(card.saved)

    def test_links_and_criteria(self):
        for file in ROOT.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                self.assertTrue((file.parent / target).is_file(), target)
        for text in (REQUEST, (ROOT / 'examples/output.md').read_text(encoding='utf-8')):
            self.assertEqual(set(re.findall(r'AC\d+', text)), {'AC1', 'AC2', 'AC3', 'AC4'})
