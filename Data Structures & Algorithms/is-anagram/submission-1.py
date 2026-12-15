class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        frequencys = {}
        frequencyt = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            if s[i] not in frequencys:
                frequencys[s[i]] = 1
            else:
                frequencys[s[i]] += 1
        for j in range(len(t)):
            if t[j] not in frequencyt:
                frequencyt[t[j]] = 1
            else:
                frequencyt[t[j]] += 1
        return frequencys == frequencyt