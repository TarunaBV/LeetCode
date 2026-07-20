class Solution:
    def minOperations(self, nums: List[int]) -> int:
        res = 0
        for i in range(len(nums) - 1):
            if nums[i+1] <= nums[i]:
                diff = abs(nums[i+1] - nums[i]) + 1
                nums[i+1] += diff
                res += diff
            
        return res