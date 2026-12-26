import unittest
from math import comb

from unique_binary_search_trees import Solution


class TestUniqueBinarySearchTrees(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        self.assertEqual(self.solution.numTrees(3), 5)

    def test_example_2(self):
        self.assertEqual(self.solution.numTrees(1), 1)

    def test_two_nodes(self):
        self.assertEqual(self.solution.numTrees(2), 2)

    def test_all_supported_sizes(self):
        for size in range(1, 20):
            with self.subTest(size=size):
                expected = comb(2 * size, size) // (size + 1)
                self.assertEqual(self.solution.numTrees(size), expected)


if __name__ == "__main__":
    unittest.main()
