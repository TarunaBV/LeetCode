class Solution:
    def rob(self, arr: list[int]) -> int:
        if len(arr) == 1:
            return arr[0]
            
        def solve(nums):
            n = len(nums)
            if n == 1:
                return nums[0]
            elif n == 2:
                return max(nums)

            dp = [-1]*n
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])
            for i in range(2, n):
                dp[i] = max(dp[i-1], nums[i] + dp[i-2])

            return dp[-1]

        return max(solve(arr[:-1]), solve(arr[1:]))