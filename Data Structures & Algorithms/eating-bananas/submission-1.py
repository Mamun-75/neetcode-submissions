class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l = 1 
        r = max(piles)
        
        while(l<r):
            speed = (l+r)//2
            hours = 0
            for p in piles:
                hours+=math.ceil(p/speed)
            
            if hours<=h:               # its okay to be max speed
                r = speed
            else:                       # need to speed up
                l = speed+1

        return l   ## as we want to return minimum speed