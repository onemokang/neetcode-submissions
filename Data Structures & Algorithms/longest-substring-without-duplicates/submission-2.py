class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # lets use sliding window
        l = 0
        countChar = set()
        max_length = 0

        for r in range(len(s)):
            while s[r] in countChar:
                countChar.remove(s[l])
                l += 1
            countChar.add(s[r])
            max_length = max(max_length, r - l + 1)
        return max_length
        
