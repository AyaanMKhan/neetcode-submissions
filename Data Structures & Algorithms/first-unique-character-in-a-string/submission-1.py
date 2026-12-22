class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        n = len(s)
        hashMap = {}

        for i, c in enumerate(s):
            if c not in hashMap:
                hashMap[c] = i
            else:
                hashMap[c] = n
        
        res = n
        for c in hashMap:
            res = min(res, hashMap[c])
        
        return -1 if res == n else res