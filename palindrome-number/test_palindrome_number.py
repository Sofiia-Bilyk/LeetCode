import unittest

from palindrome_number import Solution


class TestPalindromeNumber(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertTrue(self.solution.isPalindrome(121))

    def test_example_2(self):
        self.assertFalse(self.solution.isPalindrome(-121))

    def test_example_3(self):
        self.assertFalse(self.solution.isPalindrome(10))

    def test_zero_and_single_digit(self):
        self.assertTrue(self.solution.isPalindrome(0))
        self.assertTrue(self.solution.isPalindrome(7))

    def test_even_length_with_internal_zeros(self):
        self.assertTrue(self.solution.isPalindrome(1001))
        self.assertFalse(self.solution.isPalindrome(1011))

    def test_near_signed_32_bit_limit(self):
        self.assertTrue(self.solution.isPalindrome(2_147_447_412))
        self.assertFalse(self.solution.isPalindrome(2_147_483_647))


if __name__ == "__main__":
    unittest.main()
