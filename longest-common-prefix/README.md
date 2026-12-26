# 14. Longest Common Prefix

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/longest-common-prefix/description/

Find the longest prefix shared by every string in `strs`. Return an empty string if they share no starting characters.

**Example 1**

```
Input: strs = ["flower","flow","flight"]
Output: "fl"
```

**Example 2**

```
Input: strs = ["dog","racecar","car"]
Output: ""
```

**Constraints**

- `1 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- Each nonempty string contains only lowercase English letters.

**Approach**

Use the first string as a reference. Check each position across the strings, stopping when a string ends or a character differs. Every earlier position has already matched, so a single slice returns the longest common prefix. For n strings with shortest length m, this takes O(n × (m + 1)) time and O(1) auxiliary space, excluding the returned string.
