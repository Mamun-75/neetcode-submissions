import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = [-x for x in stones]
        heapq.heapify(h)
        while len(h)>1:
            big = heapq.heappop(h)
            small =  heapq.heappop(h)
            if big!=small:
                heapq.heappush(h, big-small)            

        return -h[0] if h else 0
        