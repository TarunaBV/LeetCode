class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        l = 0
        while l < len(nums):
            if nums[l] == val:
                nums.pop(l)
            else:
                l += 1