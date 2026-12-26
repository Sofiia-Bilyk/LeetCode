import unittest

from longest_common_prefix import Solution


class TestLongestCommonPrefix(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.longestCommonPrefix(["flower", "flow", "flight"]), "fl")

    def test_example_2(self):
        self.assertEqual(self.solution.longestCommonPrefix(["dog", "racecar", "car"]), "")

    def test_empty_string(self):
        self.assertEqual(self.solution.longestCommonPrefix(["flower", "", "flow"]), "")

    def test_shortest_string_is_the_prefix(self):
        self.assertEqual(self.solution.longestCommonPrefix(["flower", "flow", "flowing"]), "flow")

    def test_single_string(self):
        self.assertEqual(self.solution.longestCommonPrefix(["flower"]), "flower")

    def test_maximum_size_with_identical_strings(self):
        word = "a" * 200
        self.assertEqual(self.solution.longestCommonPrefix([word] * 200), word)


if __name__ == "__main__":
    unittest.main()
