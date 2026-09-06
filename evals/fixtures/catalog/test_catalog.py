import unittest

from catalog import list_items


class CatalogTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual([], list_items([]))

    def test_list_copy(self):
        items = [{"name": "Tea", "category": "drink"}]
        result = list_items(items)
        self.assertEqual(items, result)
        self.assertIsNot(items, result)


if __name__ == "__main__":
    unittest.main()
