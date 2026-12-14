class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        
        def robline(arr):
            prev2,prev1 = 0 , 0
            for x in arr:
                prev2, prev1 = prev1, max(prev1, prev2+x)
            return prev1
        
        return max( robline(nums[1:]), robline(nums[:-1]))
