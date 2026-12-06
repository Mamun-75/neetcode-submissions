class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        max_sub = nums[0]
        min_sub = nums[0]
        cur_max = 0
        cur_min = 0
        total = 0

        for n in nums:
            cur_max = max(n, cur_max + n)
            max_sub = max(max_sub, cur_max)

            cur_min = min(n, cur_min + n)
            min_sub = min(min_sub, cur_min)

            total += n
        if max_sub < 0:
            return max_sub

        return max(max_sub, total - min_sub)