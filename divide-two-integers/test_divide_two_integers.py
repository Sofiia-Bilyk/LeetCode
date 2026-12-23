import unittest

from divide_two_integers import Solution


class TestDivideTwoIntegers(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.divide(10, 3), 3)

    def test_example_2(self):
        self.assertEqual(self.solution.divide(7, -3), -2)

    def test_signs(self):
        self.assertEqual(self.solution.divide(-7, 3), -2)
        self.assertEqual(self.solution.divide(-7, -3), 2)

    def test_zero_and_small_dividend(self):
        self.assertEqual(self.solution.divide(0, -1), 0)
        self.assertEqual(self.solution.divide(2, 3), 0)

    def test_signed_32_bit_limits(self):
        minimum = -2_147_483_648
        maximum = 2_147_483_647
        self.assertEqual(self.solution.divide(minimum, -1), maximum)
        self.assertEqual(self.solution.divide(minimum, 1), minimum)
        self.assertEqual(self.solution.divide(minimum, minimum), 1)
        self.assertEqual(self.solution.divide(maximum, minimum), 0)
        self.assertEqual(self.solution.divide(minimum, 2), -1_073_741_824)
        self.assertEqual(self.solution.divide(maximum, 1), maximum)


if __name__ == "__main__":
    unittest.main()
