class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        heap = []
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        for key, val in count.items():
            heapq.heappush(heap, [-val, key])
        
        res = []
        while k:
            val, key = heapq.heappop(heap)
            res.append(key)
            k -= 1
        
        return res