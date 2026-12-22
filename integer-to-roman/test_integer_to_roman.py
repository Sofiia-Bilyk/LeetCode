import unittest

from integer_to_roman import Solution


class TestIntegerToRoman(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.intToRoman(3749), "MMMDCCXLIX")

    def test_example_2(self):
        self.assertEqual(self.solution.intToRoman(58), "LVIII")

    def test_example_3(self):
        self.assertEqual(self.solution.intToRoman(1994), "MCMXCIV")

    def test_subtractive_pairs(self):
        pairs = {4: "IV", 9: "IX", 40: "XL", 90: "XC", 400: "CD", 900: "CM"}
        for value, expected in pairs.items():
            with self.subTest(value=value):
                self.assertEqual(self.solution.intToRoman(value), expected)

    def test_boundary_values(self):
        self.assertEqual(self.solution.intToRoman(1), "I")
        self.assertEqual(self.solution.intToRoman(3999), "MMMCMXCIX")


if __name__ == "__main__":
    unittest.main()
