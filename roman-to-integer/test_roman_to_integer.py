import unittest

from roman_to_integer import Solution


class TestRomanToInteger(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.romanToInt("III"), 3)

    def test_example_2(self):
        self.assertEqual(self.solution.romanToInt("LVIII"), 58)

    def test_example_3(self):
        self.assertEqual(self.solution.romanToInt("MCMXCIV"), 1994)

    def test_subtractive_pairs(self):
        pairs = {"IV": 4, "IX": 9, "XL": 40, "XC": 90, "CD": 400, "CM": 900}
        for numeral, expected in pairs.items():
            with self.subTest(numeral=numeral):
                self.assertEqual(self.solution.romanToInt(numeral), expected)

    def test_boundary_values(self):
        self.assertEqual(self.solution.romanToInt("I"), 1)
        self.assertEqual(self.solution.romanToInt("MMMCMXCIX"), 3999)


if __name__ == "__main__":
    unittest.main()
