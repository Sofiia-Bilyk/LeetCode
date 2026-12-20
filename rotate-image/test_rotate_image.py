import unittest

from rotate_image import Solution


class TestRotateImage(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        self.assertIsNone(self.solution.rotate(matrix))
        self.assertEqual(matrix, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])

    def test_example_2(self):
        matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]])

    def test_single_cell(self):
        matrix = [[-1000]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, [[-1000]])

    def test_two_by_two(self):
        matrix = [[-2, 0], [3, -2]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, [[3, -2], [-2, 0]])

    def test_maximum_size(self):
        matrix = [list(range(start, start + 20)) for start in range(0, 400, 20)]
        expected = [list(column) for column in zip(*reversed(matrix))]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)


if __name__ == "__main__":
    unittest.main()
