class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        

        res, sol = [], []


        def dfs(i, curSum):
            if curSum == 0:
                res.append(sol.copy())
                return
            
            while i >= len(candidates) or curSum < 0:
                return
            

            sol.append(candidates[i])
            dfs(i, curSum - candidates[i])
            sol.pop()
            dfs(i+1, curSum)


        dfs(0, target)
        return res