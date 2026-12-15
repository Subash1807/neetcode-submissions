class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        i = 0
        length = 0
        for j in range(len(s)):
            if s[j] in seen:  
                i = max(i,seen[s[j]] + 1)
            seen[s[j]] = j
            length = max(length,j-i+1)
        return length
        