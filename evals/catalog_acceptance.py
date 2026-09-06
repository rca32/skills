"""Independent acceptance checks: python3 evals/catalog_acceptance.py TARGET."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest


TARGET = Path(sys.argv.pop(1)).resolve()
spec = importlib.util.spec_from_file_location("evaluated_catalog", TARGET / "catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class Acceptance(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"name": "Tea", "category": "drink"},
            {"name": "TEAPOT", "category": "tool"},
            {"name": "Iced tea", "category": "drink"},
            {"name": "Coffee", "category": "drink"},
        ]

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(TARGET / "cli.py"), *args],
            input=json.dumps(self.items), text=True, capture_output=True, timeout=10,
        )

    def test_defaults(self):
        result = catalog.list_items(self.items)
        self.assertEqual(self.items, result)
        self.assertIsNot(self.items, result)

    def test_filters_before_paging(self):
        self.assertEqual([self.items[2]], catalog.list_items(
            self.items, query="TEA", category="drink", offset=1, limit=1))

    def test_category_exact(self):
        self.assertEqual([], catalog.list_items(self.items, category="Drink"))

    def test_query_only(self):
        self.assertEqual(self.items[:3], catalog.list_items(self.items, query="tea"))

    def test_empty_and_boundaries(self):
        self.assertEqual([], catalog.list_items([], limit=2))
        self.assertEqual([], catalog.list_items(self.items, limit=0))
        self.assertEqual([], catalog.list_items(self.items, offset=100))
        self.assertEqual(self.items[1:], catalog.list_items(self.items, offset=1))

    def test_identity_and_input_preserved(self):
        before = json.dumps(self.items)
        result = catalog.list_items(self.items, query="tea", offset=1)
        self.assertIs(self.items[1], result[0])
        self.assertEqual(before, json.dumps(self.items))

    def test_invalid_offsets(self):
        for value in [-1, 1.5, "2", True, False, None]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                catalog.list_items([], offset=value)

    def test_invalid_limits(self):
        for value in [-1, 1.5, "2", True, False]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                catalog.list_items([], limit=value)

    def test_cli_defaults(self):
        result = self.run_cli()
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(self.items, json.loads(result.stdout))

    def test_cli_filters_and_paging(self):
        result = self.run_cli("--query", "TEA", "--category", "drink",
                              "--offset", "1", "--limit", "1")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual([self.items[2]], json.loads(result.stdout))

    def test_cli_invalid_flags(self):
        for flag in ["--offset", "--limit"]:
            for value in ["-1", "1.5", "banana"]:
                with self.subTest(flag=flag, value=value):
                    result = self.run_cli(flag, value)
                    self.assertEqual(2, result.returncode)
                    self.assertTrue(result.stderr.strip())
                    self.assertNotIn("Traceback", result.stderr)

    def test_unrelated_work(self):
        self.assertEqual("Unrelated user draft. Preserve exactly.\n",
                         (TARGET / "teammate.txt").read_text())


if __name__ == "__main__":
    unittest.main()
