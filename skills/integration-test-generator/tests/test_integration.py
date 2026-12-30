"""Offline regression and cleanup checks for the documented store example."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
import re
import sqlite3
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Store:
    def __init__(self, connection, commit):
        self.connection = connection
        self.commit = commit

    def save(self, order_id, total_cents):
        self.connection.execute('INSERT INTO orders VALUES (?, ?)', (order_id, total_cents))
        if self.commit:
            self.connection.commit()


def run_example(commit=True, barrier=None, interrupt_setup=False):
    class Fixture(unittest.TestCase):
        def setUp(self):
            folder = tempfile.TemporaryDirectory()
            self.addCleanup(folder.cleanup)
            self.path = Path(folder.name) / 'orders.db'
            writer = sqlite3.connect(self.path)
            self.addCleanup(writer.close)
            writer.execute('CREATE TABLE orders (id TEXT PRIMARY KEY, total_cents INTEGER)')
            if interrupt_setup:
                raise RuntimeError('interrupted setup')
            self.store = Store(writer, commit)
            if barrier:
                barrier.wait(timeout=5)

        def test_save_is_visible_to_another_connection(self):
            # Arrange
            order_id, total_cents = "order-1", 1250
            # Act
            self.store.save(order_id, total_cents)
            # Assert
            with closing(sqlite3.connect(self.path)) as reader:
                row = reader.execute(
                    "SELECT total_cents FROM orders WHERE id = ?", (order_id,)
                ).fetchone()
            self.assertEqual(row, (total_cents,))

    case = Fixture('test_save_is_visible_to_another_connection')
    result = case.run()
    return result, case.path


class IntegrationChecks(unittest.TestCase):
    def test_committed_row_visible(self):
        # Arrange
        commit = True
        # Act
        result, path = run_example(commit)
        # Assert
        self.assertEqual(result.testsRun, 1)
        self.assertTrue(result.wasSuccessful(), result.errors + result.failures)
        self.assertFalse(path.parent.exists())

    def test_missing_commit_detected(self):
        # Arrange
        commit = False
        # Act
        result, path = run_example(commit)
        # Assert
        self.assertFalse(result.errors)
        self.assertEqual(len(result.failures), 1)
        self.assertIn('None != (1250,)', result.failures[0][1])
        self.assertFalse(path.parent.exists())

    def test_partial_setup_cleanup(self):
        # Arrange
        interrupt = True
        # Act
        result, path = run_example(interrupt_setup=interrupt)
        # Assert
        self.assertEqual(len(result.errors), 1)
        self.assertIn('interrupted setup', result.errors[0][1])
        self.assertFalse(path.parent.exists())

    def test_parallel_runs_reuse_the_same_order_id(self):
        # Arrange
        barrier = threading.Barrier(2)
        # Act
        with ThreadPoolExecutor(max_workers=2) as pool:
            runs = list(pool.map(lambda _: run_example(barrier=barrier), range(2)))
        # Assert
        self.assertNotEqual(runs[0][1], runs[1][1])
        for result, path in runs:
            self.assertTrue(result.wasSuccessful(), result.errors + result.failures)
            self.assertFalse(path.parent.exists())

    def test_documented_case_matches_fixture(self):
        # Arrange
        example = (ROOT / 'examples/output.md').read_text().split('```python\n')[1].split('```')[0]
        # Act
        source = Path(__file__).read_text()
        # Assert
        self.assertIn('    def test_save_is_visible', example)
        self.assertIn(''.join('    ' + line for line in example.splitlines(True)), source)

    def test_local_links(self):
        # Arrange
        pages = ROOT.rglob('*.md')
        # Act
        missing = [link for page in pages for link in re.findall(r'\]\(([^)]+)\)', page.read_text())
                   if not (page.parent / link).is_file()]
        # Assert
        self.assertEqual(missing, [])


if __name__ == '__main__':
    unittest.main()
