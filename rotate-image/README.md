# 48. Rotate Image

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/rotate-image/description/

Rotate an `n × n` integer matrix 90 degrees clockwise in place, using the input matrix to store the result.

**Example 1**

```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]
```

**Example 2**

```
Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]
```

**Constraints**

- `n == matrix.length == matrix[i].length`
- `1 <= n <= 20`
- `-1000 <= matrix[i][j] <= 1000`

**Approach**

Transpose the matrix by swapping each entry above the main diagonal with its counterpart below it. Then reverse every row in place. An entry at `(row, column)` ends up at `(column, n - 1 - row)`. This takes O(n²) time and O(1) auxiliary space.
