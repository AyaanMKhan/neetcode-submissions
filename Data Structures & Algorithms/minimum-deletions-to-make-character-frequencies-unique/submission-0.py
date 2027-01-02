class Solution:
    def minDeletions(self, s: str) -> int:
        
        count = {}

        for c in s:
            count[c] = 1 + count.get(c, 0)
        
        res = 0
        prev = []
        for i, key in enumerate(count):
            while prev and count[key] in prev:
                if count[key] == 0:
                    break
                count[key] -= 1
                res += 1

            prev.append(count[key])
        
        print(prev)
        return res