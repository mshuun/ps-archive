class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = {}
        for i, num in enumerate(nums):
            num2 = target - num
            if num2 in d:
                return [d[num2], i]
            d[num] = i
