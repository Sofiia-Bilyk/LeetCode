# 6. Zigzag Conversion

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/zigzag-conversion/description/

Arrange the characters of `s` in a zigzag across `numRows` rows, moving down to the bottom row and then back up to the top. Return the characters read row by row from top to bottom.

**Example 1:**

```
Input: s = "PAYPALISHIRING", numRows = 3
Output: "PAHNAPLSIIGYIR"
```

**Example 2:**

```
Input: s = "PAYPALISHIRING", numRows = 4
Output: "PINALSIGYAHRPI"
```

**Example 3:**

```
Input: s = "A", numRows = 1
Output: "A"
```

**Constraints:**

- `1 <= s.length <= 1000`
- `1 <= numRows <= 1000`
- `s` contains only uppercase and lowercase English letters, commas, and periods.

**Approach**

Keep a list of characters for each row and reverse direction at the first and last rows. Join the rows in order. A single row or at least one row per character leaves the input unchanged. The algorithm takes O(n) time and O(n) auxiliary space for a string of length n.
