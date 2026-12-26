"""Check the example transcript and bundled resources, without a live agent."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
TRANSCRIPT = (ROOT / 'examples/output.md').read_text(encoding='utf-8')
TURNS = re.split(r'^# .*$', TRANSCRIPT, flags=re.M)[1:]


class InterviewExample(unittest.TestCase):
    def test_questions_wait_for_answers(self):
        self.assertEqual(len(TURNS), 3)
        for turn in TURNS[:2]:
            self.assertEqual(turn.count('?'), 1)
            self.assertIn('I recommend', turn)
        self.assertNotIn('?', TURNS[-1])

    def test_planning_handoff(self):
        for phrase in ('AC1', 'AC2', 'AC3', 'search/terms.md', 'No files changed',
                       'Open point', 'No ADR proposed'):
            self.assertIn(phrase, TURNS[-1])

    def test_attribution_and_templates(self):
        license_text = (ROOT / 'LICENSE').read_text(encoding='utf-8')
        self.assertIn('Copyright (c) 2026 Matt Pocock', license_text)
        self.assertIn('MIT License', license_text)
        for name in ('ADR-FORMAT.md', 'CONTEXT-FORMAT.md'):
            self.assertTrue((ROOT / name).is_file())
            self.assertIn(name, (ROOT / 'SKILL.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
