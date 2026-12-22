class Solution:
    def firstUniqChar(self, s: str) -> int:
        

        hashMap = {}

        for i, c in enumerate(s):
            hashMap[c] = 1 + hashMap.get(c, 0)
        

        for i in range(len(s)):
            if hashMap[s[i]] == 1:
                return i

        return -1