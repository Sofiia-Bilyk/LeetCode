# 13. Roman to Integer

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/roman-to-integer/description/

Convert a valid Roman numeral `s` to an integer. The symbols `I`, `V`, `X`, `L`, `C`, `D`, and `M` represent 1, 5, 10, 50, 100, 500, and 1000, respectively. Add their values except in the pairs `IV`, `IX`, `XL`, `XC`, `CD`, and `CM`, where the smaller value is subtracted from the larger one.

**Example 1:**

```
Input: s = "III"
Output: 3
```

**Example 2:**

```
Input: s = "LVIII"
Output: 58
```

**Example 3:**

```
Input: s = "MCMXCIV"
Output: 1994
```

**Constraints:**

- `1 <= s.length <= 15`
- `s` contains only the seven Roman numeral symbols.
- `s` represents an integer between 1 and 3999.

**Approach**

Scan from right to left, keeping the value of the symbol immediately to the right. Subtract the current value when it is smaller than that neighbor and add it otherwise. This takes O(n) time and O(1) auxiliary space.
