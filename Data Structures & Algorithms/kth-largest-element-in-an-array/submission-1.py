class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        h = []
        for x in nums:
            heapq.heappush(h,x)
        while len(h)>k:
            heapq.heappop(h)
        
        return h[0]