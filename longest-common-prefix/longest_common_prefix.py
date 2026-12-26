class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = strs[0]
        for index, character in enumerate(first):
            for word in strs:
                if index == len(word) or word[index] != character:
                    return first[:index]
        return first
