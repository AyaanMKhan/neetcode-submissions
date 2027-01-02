class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:

        people.sort()

        res = 0
        l = 0
        r = len(people)-1
        run_sum = 0

        while l <= r:
            run_sum += people[r]
            r -= 1

            if run_sum + people[l] <= limit:
                l += 1
            
            res += 1  
            run_sum = 0  
        
        return res