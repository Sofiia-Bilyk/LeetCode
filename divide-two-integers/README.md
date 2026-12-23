# 29. Divide Two Integers

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/divide-two-integers/description/

Compute the integer quotient of `dividend` and `divisor` using addition, subtraction, comparisons, and bit shifts. Truncate toward zero and clamp the result to the signed 32-bit integer range.

**Example 1:**

```
Input: dividend = 10, divisor = 3
Output: 3
```

**Example 2:**

```
Input: dividend = 7, divisor = -3
Output: -2
```

**Constraints:**

- `-2^31 <= dividend, divisor <= 2^31 - 1`
- `divisor != 0`

**Approach**

Convert both operands to nonpositive values to accommodate the full signed 32-bit range. Double the divisor using bit shifts until the next doubling would exceed the remaining magnitude or overflow. Work backward through those powers of two, subtracting each chunk that fits and accumulating its contribution to the quotient. Apply the original sign at the end, with a special case for the sole overflowing quotient. This uses O(log |dividend|) time for nonzero dividends and O(1) auxiliary space.
