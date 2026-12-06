# 8. String to Integer (atoi)

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/string-to-integer-atoi/description/

Convert a string `s` to a signed 32-bit integer. Skip leading spaces, read one optional sign, and consume consecutive decimal digits until the first non-digit or the end of the string. Return zero if no digits are read. Clamp values outside the signed 32-bit range to the nearest endpoint. Perform the conversion manually.

**Example 1:**

```
Input: s = "42"
Output: 42
```

**Example 2:**

```
Input: s = " -042"
Output: -42
```

**Example 3:**

```
Input: s = "1337c0d3"
Output: 1337
```

**Constraints:**

- `0 <= s.length <= 200`
- `s` contains English letters, digits, spaces, plus signs, minus signs, and periods.

**Approach**

Build the magnitude one digit at a time using character codes. Before appending each digit, check whether the result would exceed the limit for the chosen sign. This takes O(n) time and O(1) auxiliary space.
