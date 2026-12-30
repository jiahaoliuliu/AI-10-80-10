"""Run the sample APK on an explicitly selected disposable emulator."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

APP = 'sample.dashboard'
TEST = APP + '.test'
CLASS = APP + '.DashboardTest'
RUNNER = TEST + '/androidx.test.runner.AndroidJUnitRunner'


def adb(*args):
    serial = os.environ.get('ANDROID_SERIAL', '')
    if not re.fullmatch(r'emulator-\d+', serial):
        raise RuntimeError('Set ANDROID_SERIAL to a disposable emulator serial')
    return subprocess.check_output(['adb', '-s', serial, *args], text=True, timeout=120)


def uninstall(package):
    if 'Success' not in adb('uninstall', package):
        raise RuntimeError('Could not remove fixture ' + package)


class InstrumentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if adb('shell', 'getprop', 'sys.boot_completed').strip() != '1':
            raise RuntimeError('Emulator is not ready')
        installed = adb('shell', 'pm', 'list', 'packages').splitlines()
        if any('package:' + name in installed for name in (APP, TEST)):
            raise RuntimeError('Fixture package already present. Use a fresh emulator.')
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        root = shutil.copytree(Path(__file__).parent / 'fixture', Path(temp.name) / 'app',
                               ignore=shutil.ignore_patterns('build', '.gradle', 'local.properties'))
        subprocess.run(['gradle', 'assembleDebug', 'assembleDebugAndroidTest'],
                       cwd=root, check=True, timeout=300)
        for folder, package in [('debug', APP), ('androidTest/debug', TEST)]:
            apk, = (root / 'build/outputs/apk' / folder).glob('*.apk')
            if 'Success' not in adb('install', str(apk)):
                raise RuntimeError('Could not install fixture ' + package)
            cls.addClassCleanup(uninstall, package)

    def test_focused(self):
        # Arrange
        target = CLASS + '#standardAccountExcludesPremiumExport'
        # Act
        result = adb('shell', 'am', 'instrument', '-w', '-e', 'class', target, RUNNER)
        # Assert
        self.assertIn('OK (1 test)', result)
        self.assertNotIn('FAILURES', result)

    def test_suite(self):
        # Arrange
        target = CLASS
        # Act
        result = adb('shell', 'am', 'instrument', '-w', '-e', 'class', target, RUNNER)
        # Assert
        self.assertIn('OK (3 tests)', result)
        self.assertNotIn('FAILURES', result)


if __name__ == '__main__':
    unittest.main()
