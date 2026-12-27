"""Compile a small Android fixture and run pure Kotlin behavior on the JVM."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixture'
COMPILER = shutil.which('kotlinc')
ANDROID = os.environ.get('ANDROID_JAR')


class ScaffoldExample(unittest.TestCase):
    def test_links_and_coverage(self):
        for file in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                if not link.startswith('https://'):
                    self.assertTrue((file.parent / link).is_file(), link)
        criteria = []
        for name in ('input', 'output'):
            text = (ROOT / f'examples/{name}.md').read_text(encoding='utf-8')
            criteria.append(set(re.findall(r'AC[0-9]+', text)))
        self.assertEqual(criteria[0], {'AC1', 'AC2', 'AC3'})
        self.assertEqual(criteria[1], criteria[0])

    @unittest.skipUnless(COMPILER and shutil.which('java'), 'Requires kotlinc and java')
    def test_state_transitions(self):
        with tempfile.TemporaryDirectory() as work:
            jar = Path(work) / 'checks.jar'
            subprocess.run([COMPILER, 'FavoriteState.kt', 'StateChecks.kt',
                            '-include-runtime', '-d', jar], cwd=FIXTURE, check=True, timeout=120)
            subprocess.run(['java', '-jar', jar], check=True, timeout=30)

    @unittest.skipUnless(COMPILER and ANDROID, 'Requires kotlinc and ANDROID_JAR')
    def test_host_compiles(self):
        with tempfile.TemporaryDirectory() as work:
            subprocess.run([COMPILER, '-classpath', ANDROID, 'FavoriteState.kt',
                            'FavoriteButton.kt', 'RestaurantRow.kt', '-d', work],
                           cwd=FIXTURE, check=True, timeout=120)
            self.assertTrue((Path(work) / 'example/favorites/RestaurantRow.class').is_file())


if __name__ == '__main__':
    unittest.main()
