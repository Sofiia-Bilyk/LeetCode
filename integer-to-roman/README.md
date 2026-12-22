# 12. Integer to Roman

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/integer-to-roman/description/

Convert an integer `num` into its canonical Roman numeral representation. Use the symbols I, V, X, L, C, D, and M for 1, 5, 10, 50, 100, 500, and 1000. Use the subtractive pairs IV, IX, XL, XC, CD, and CM for 4, 9, 40, 90, 400, and 900.

**Example 1:**

```
Input: num = 3749
Output: "MMMDCCXLIX"
```

**Example 2:**

```
Input: num = 58
Output: "LVIII"
```

**Example 3:**

```
Input: num = 1994
Output: "MCMXCIV"
```

**Constraints:**

- `1 <= num <= 3999`

**Approach**

Visit numeral values in descending order, including all six subtractive pairs. Repeatedly append the largest available symbol and subtract its value from the remaining number. The fixed input range bounds the number of iterations and output length, so time and auxiliary space are O(1).
