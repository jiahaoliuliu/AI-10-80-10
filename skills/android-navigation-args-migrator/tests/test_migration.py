"""Check the decoded navigation argument contract on the JVM."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COMPILER = shutil.which('kotlinc')
JAVA = shutil.which('java')


class Documentation(unittest.TestCase):
    def test_links_and_criteria(self):
        for file in ROOT.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                self.assertTrue((file.parent / target).is_file(), target)
        for name in ('input', 'output'):
            content = (ROOT / f'examples/{name}.md').read_text(encoding='utf-8')
            self.assertEqual(set(re.findall(r'AC\d+', content)), {'AC1', 'AC2', 'AC3', 'AC4'})


@unittest.skipUnless(COMPILER and JAVA, 'Requires kotlinc and java')
class Migration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.jar = Path(temp.name) / 'checks.jar'
        subprocess.run([COMPILER, 'Product.kt', 'Checks.kt', '-include-runtime', '-d', cls.jar],
                       cwd=ROOT / 'tests/fixture', check=True, timeout=120)

    def verify(self, case):
        subprocess.run([JAVA, '-jar', self.jar, case], check=True, timeout=30)

    def test_legacy_and_canonical_keys(self):
        self.verify('compatibility')

    def test_reject_invalid_before_loading(self):
        self.verify('invalid')

    def test_defaults_only_on_omission(self):
        self.verify('defaults')

    def test_warm_rejection_and_sanitized_event(self):
        self.verify('recovery')

    def test_late_response_and_restoration(self):
        self.verify('restore')
