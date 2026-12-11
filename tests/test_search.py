import unittest
from calc.sorting import search


class SearchTests(unittest.TestCase):

    def test_found_middle(self):
        values = [1, 3, 10, 27, 69]
        index = search(values, 10)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 10)

    def test_found_first(self):
        values = [-10, 0, 5, 20]
        index = search(values, -10)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], -10)

    def test_found_last(self):
        values = [2, 4, 6, 8, 100]
        index = search(values, 100)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 100)

    def test_found_index_zero(self):
        """Индекс 0 — корректный результат, не None."""
        values = [0, 1, 2]
        index = search(values, 0)
        self.assertIsNotNone(index)
        self.assertEqual(index, 0)

    def test_not_found(self):
        values = [1, 3, 5, 7]
        self.assertIsNone(search(values, 4))

    def test_not_found_below(self):
        values = [10, 20, 30]
        self.assertIsNone(search(values, 5))

    def test_not_found_above(self):
        values = [10, 20, 30]
        self.assertIsNone(search(values, 99))

    def test_single_element_found(self):
        index = search([7], 7)
        self.assertIsNotNone(index)
        self.assertEqual(index, 0)

    def test_single_element_not_found(self):
        self.assertIsNone(search([7], 8))

    def test_duplicates_found(self):
        """При повторах возвращает какой-либо индекс, указывающий на нужное значение."""
        values = [2, 2, 2, 5, 5]
        index = search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_duplicates_target_at_end(self):
        values = [1, 2, 2, 5, 5]
        index = search(values, 5)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 5)

    def test_negative_values(self):
        values = [-100, -50, -10, 0]
        index = search(values, -50)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], -50)


if __name__ == "__main__":
    unittest.main()
