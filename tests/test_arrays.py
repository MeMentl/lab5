import unittest
from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        original = [-9, 5, -9, 8]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty_list(self):
        values = []
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [50]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(values, [50])

    def test_all_same_values(self):
        original = [5, 5, 5, 5, 5]
        values = original[:]
        shuffle(values, seed=5)
        self.assertEqual(values, original)

    def test_with_duplicates(self):
        original = [1, 1, 2, 2, 3, 4, 4]
        values = original[:]
        shuffle(values, seed=45)
        self.assertIsNone(shuffle(original[:], seed=0))
        self.assertCountEqual(values, original)

    def test_length_preserved(self):
        original = [10, 20, 30, 40, 50]
        values = original[:]
        shuffle(values, seed=5)
        self.assertEqual(len(values), len(original))

    def test_reproducibility(self):
# Одинаковый seed на двух копиях даёт одинаковый результат
        original = [1, 2, 3, 4, 5, 6, 7]
        a = original[:]
        b = original[:]
        shuffle(a, seed=88)
        shuffle(b, seed=88)
        self.assertEqual(a, b)

    def test_different_seeds_may_differ(self):
# При разных seed хотя бы один из нескольких запусков даёт другой порядок
        original = list(range(10))
        results = set()
        for seed in range(20):
            values = original[:]
            shuffle(values, seed=seed)
            results.add(tuple(values))
        # должно быть больше одного уникального порядка
        self.assertGreater(len(results), 1)

    def test_returns_none(self):
        values = [1, 2, 3, 4]
        self.assertIsNone(shuffle(values, seed=0))

    def test_composition_large(self):
        original = list(range(-10, 11))
        values = original[:]
        shuffle(values, seed=123)
        self.assertCountEqual(values, original)


if __name__ == "__main__":
    unittest.main()
