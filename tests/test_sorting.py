import unittest
from calc.sorting import METHODS


class SortingTests(unittest.TestCase):

    ARRAYS = [
        [9],                            # один элемент
        [1, 2, 3, 4, 5],                # отсортированный asc
        [1, 1, 1],                      # все одинаковые
        [5, 4, 3, 2, 1],                # отсортированный desc
        [5 , 8, 4, 2, 3, 5, 9, 2, 7],   # случайный с повторами  
        [-3, -1, -2, 0, 2, 1],          # отрицательные и нулевые
    ]

    def sort_method(self, name, method):
        for original in self.ARRAYS:
            # по возрастанию
            with self.subTest(method=name, case=original, order="asc"):
                values = original[:]
                result = method(values, False)
                self.assertIsNone(result)
                self.assertEqual(values, sorted(original))

            # по убыванию
            with self.subTest(method=name, case=original, order="desc"):
                values = original[:]
                result = method(values, True)
                self.assertIsNone(result)
                self.assertEqual(values, sorted(original, reverse=True))

    def test_bubble(self):
        self.sort_method("bubble", METHODS["bubble"])

    def test_selection(self):
        self.sort_method("selection", METHODS["selection"])

    def test_insertion(self):
        self.sort_method("insertion", METHODS["insertion"])

    def test_counting(self):
        self.sort_method("counting", METHODS["counting"])

    def test_quick(self):
        self.sort_method("quick", METHODS["quick"])


if __name__ == "__main__":
    unittest.main()
