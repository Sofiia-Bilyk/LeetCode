# 9. Palindrome Number

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/palindrome-number/description/

Return whether the decimal representation of the integer `x` reads the same in both directions.

**Example 1:**

```
Input: x = 121
Output: true
```

**Example 2:**

```
Input: x = -121
Output: false
```

**Example 3:**

```
Input: x = 10
Output: false
```

**Constraints:**

- `-2^31 <= x <= 2^31 - 1`

**Approach**

Reject negative numbers and positive numbers ending in zero. Move digits from the end of the number into a reversed accumulator until it equals or exceeds the remaining number. Compare the two halves directly for even lengths, or drop the middle digit from the accumulator for odd lengths. This uses arithmetic throughout and takes O(d) time for d decimal digits and O(1) auxiliary space.
