class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        res = nums[0]
        for i in nums:
            if abs(i) < abs(res):
                res = i
            elif abs(i) == abs(res):
                res = max(i, res)

        return res 