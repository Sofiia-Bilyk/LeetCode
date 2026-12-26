# 96. Unique Binary Search Trees

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/unique-binary-search-trees/description/

Count the structurally distinct binary search trees that use each integer from 1 through `n` exactly once.

**Example 1**

```
Input: n = 3
Output: 5
```

**Example 2**

```
Input: n = 1
Output: 1
```

**Constraints**

- `1 <= n <= 19`

**Approach**

Build a table of counts by tree size. Each root determines the number of smaller values on its left and larger values on its right. Multiply the two subtree counts because every left subtree can be paired with every right subtree. Sum these products over all root choices. An empty subtree counts as one choice, so roots at either end of the range still contribute. This takes O(n²) time and O(n) auxiliary space.
