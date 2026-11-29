class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers)-1
        for i , n in enumerate (numbers):
            summ = numbers[left]+numbers[right]
            if  summ == target:
                return [left+1,right+1]
            elif summ > target:
                right -=1
            else:
                left+=1
        return -1
