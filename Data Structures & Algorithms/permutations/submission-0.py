class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        
        res, sol = [], []

        def dfs(i):
            if i >= len(nums):
                res.append(sol.copy())
                return
            
            for x in nums:
                if x not in sol:
                    sol.append(x)
                    dfs(i+1)
                    sol.pop()
            

        dfs(0)
        return res