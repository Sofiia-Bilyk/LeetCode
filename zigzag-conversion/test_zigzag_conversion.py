import unittest

from zigzag_conversion import Solution


class TestZigzagConversion(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.convert("PAYPALISHIRING", 3), "PAHNAPLSIIGYIR")

    def test_example_2(self):
        self.assertEqual(self.solution.convert("PAYPALISHIRING", 4), "PINALSIGYAHRPI")

    def test_example_3(self):
        self.assertEqual(self.solution.convert("A", 1), "A")

    def test_single_row_with_multiple_characters(self):
        self.assertEqual(self.solution.convert("Ab,c.", 1), "Ab,c.")

    def test_two_rows_with_punctuation(self):
        self.assertEqual(self.solution.convert("Ab,c.", 2), "A,.bc")

    def test_more_rows_than_characters(self):
        self.assertEqual(self.solution.convert("ABC", 1000), "ABC")


if __name__ == "__main__":
    unittest.main()
