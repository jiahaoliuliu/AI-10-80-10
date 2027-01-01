"""Keep independent Step 6 installations compatible."""
import unittest
from pathlib import Path


class DescriptionGuideTests(unittest.TestCase):
    def test_standalone_guide_matches_orchestrator_fallback(self):
        skills = Path(__file__).resolve().parents[1] / "skills"
        guide = Path("assets/pr-description.md")
        primary = skills / "create-pull-request-description" / guide
        fallback = skills / "structured-pull-request" / guide
        self.assertEqual(primary.read_text(encoding="utf-8"),
                         fallback.read_text(encoding="utf-8"))
