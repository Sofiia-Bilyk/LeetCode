import unittest

from string_to_integer_atoi import Solution


class TestStringToIntegerAtoi(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.myAtoi("42"), 42)

    def test_example_2(self):
        self.assertEqual(self.solution.myAtoi(" -042"), -42)

    def test_stops_at_first_non_digit(self):
        self.assertEqual(self.solution.myAtoi("1337c0d3"), 1337)
        self.assertEqual(self.solution.myAtoi("  +0012.5"), 12)
        self.assertEqual(self.solution.myAtoi("0-1"), 0)

    def test_no_digits_at_start(self):
        for value in ("", "   ", "-", "+-12", "- 12", "words and 987"):
            with self.subTest(value=value):
                self.assertEqual(self.solution.myAtoi(value), 0)

    def test_signed_32_bit_limits(self):
        cases = {
            "2147483646": 2_147_483_646,
            "2147483647": 2_147_483_647,
            "2147483648": 2_147_483_647,
            "-2147483647": -2_147_483_647,
            "-2147483648": -2_147_483_648,
            "-2147483649": -2_147_483_648,
            "9" * 200: 2_147_483_647,
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(self.solution.myAtoi(value), expected)


if __name__ == "__main__":
    unittest.main()
