class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        windowsum = 0
        minsumsize = float('inf')

        for right in range(len(nums)):
            windowsum += nums[right]
            while windowsum>=target:
                minsumsize = min(minsumsize,right-left+1)
                windowsum -= nums[left]
                left += 1
        
        return 0 if minsumsize == float('inf') else minsumsize
        #using variable length sliding window