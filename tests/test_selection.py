import unittest
from calc.selection import statistic


class StatisticTests(unittest.TestCase):
 
# • Проверить k = 1, k = len(values) и промежуточное k

    def test_k_first(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 1, seed=0), 11)

    def test_k_middle(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 4, seed=1), 35)

    def test_k_last(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 9, seed=1), 87)

# • Проверить один элемент, 2–5 элементов, прямой и обратный порядок,
#       отрицательные значения, повторы и одинаковые значения

    def test_1_element(self):
        self.assertEqual(statistic([50], 1), 50)

    def test_2_elements(self):
        values = [10, 20]
        self.assertEqual(statistic(values, 1, seed=0), 10)
        values = [10, 20]
        self.assertEqual(statistic(values, 2, seed=0), 20)

    def test_asc_order(self):
        values = [1, 2, 3, 4, 5]
        self.assertEqual(statistic(values, 3, seed=5), 3)

    def test_desc_order(self):
        values = [5, 4, 3, 2, 1]
        self.assertEqual(statistic(values, 1, seed=5), 1)
        values = [5, 4, 3, 2, 1]
        self.assertEqual(statistic(values, 5, seed=5), 5)

    def test_negative_values(self):
        values = [-10, -20, -50, -30]
        self.assertEqual(statistic(values, 1, seed=1), -50)
        values = [-10, -20, -50, -30]
        self.assertEqual(statistic(values, 4, seed=1), -10)

    def test_duplicates(self):
        values = [2, 1, 3, 3]
        self.assertEqual(statistic(values, 3, seed=1), 3)    

    def test_all_same(self):
        values = [5, 5, 5, 5]
        self.assertEqual(statistic(values, 2, seed=1), 5)

# •	Проверить ValueError для пустого списка, k = 0,
#               отрицательного (rank) k, k > len(values), k = 1.5 и k = True

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)
            
    def test_rank_0(self):
        with self.assertRaises(ValueError):
            statistic([], 0)
            
    def test_rank_negative(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], -1)

    def test_rank_outofindex(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 4)

    def test_rank_float(self): # k is float
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 1.5)

    def test_rank_bool(self): # k is bool
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)

# • На нескольких небольших массивах проверить все допустимые k и несколько seed
    def test_all_ranks(self): # seed=1
        original = [50, -20, 40, 40]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=1)
                self.assertEqual(result, expected[k - 1])
                self.assertEqual(sorted(values), expected)

    def test_all_ranks_seed0(self): #seed=0
        original = [1, -8, 0, 3, -3, 3]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=0)
                self.assertEqual(result, expected[k - 1])
                self.assertEqual(sorted(values), expected)

    def test_all_ranks_no_seed(self): # no seed
        original = [10, -10, 50, -50, 40]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k)
                self.assertEqual(result, expected[k - 1])

# • После поиска проверить сохранение состава списка: sorted(values) == sorted(original) 
    def test_composition_preserved(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        values = original[:]
        statistic(values, 5, seed=42)
        self.assertEqual(sorted(values), sorted(original))


if __name__ == "__main__":
    unittest.main()
