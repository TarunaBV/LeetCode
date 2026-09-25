class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        if len(nums) == 1:
            return True
        mid = nums[len(nums)//2]
        if nums.count(mid) == 1:
            return True
        else:
            return False