class Solution:
    def frequencySort(self, s: str) -> str:
        
        hashMap = {}

        for i in range(len(s)):
            hashMap[s[i]] = 1 + hashMap.get(s[i], 0)
        
        res = []
        for key, val in hashMap.items():
            res.append([val, key])
        
        res = sorted(res, reverse=True)

        sol = []
        
        for i in range(len(res)):
            while res[i][0] > 0:
                sol.append(res[i][1])
                res[i][0] -= 1
            
        

        return "".join(sol)