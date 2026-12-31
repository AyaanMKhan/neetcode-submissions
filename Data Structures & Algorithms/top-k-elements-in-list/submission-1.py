class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        heap = []
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        for key, val in count.items():
            heapq.heappush(heap, [val, key])
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res
