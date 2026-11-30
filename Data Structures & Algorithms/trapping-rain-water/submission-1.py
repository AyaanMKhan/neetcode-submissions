class Solution:
    def trap(self, height: List[int]) -> int:
        
        l = 0
        r = len(height)-1

        maxLeft = height[l]
        maxRight = height[r]

        water = 0
        while l <= r:
            if maxRight > maxLeft:
                diff = maxLeft - height[l]
                if diff > 0:
                    water += diff
                
                maxLeft = max(maxLeft, height[l])
                l += 1
            else:
                diff = maxRight - height[r]
                if diff > 0:
                    water += diff
                maxRight = max(maxRight, height[r])
                r -= 1
        
        return water