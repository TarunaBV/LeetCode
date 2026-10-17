class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        ans = 0
        for i, v in enumerate(nums):
            if (i - k < 0 or v > nums[i-k]) and (i+k > len(nums) - 1 or v > nums[i+k]):
                ans += v

        return ans
        