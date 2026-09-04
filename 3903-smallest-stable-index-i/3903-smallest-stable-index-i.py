class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)

        maxarr = [0] * n
        minarr = [0] * n

        maxarr[0] = nums[0]
        minarr[n - 1] = nums[n - 1]

        for i in range(1, n):
            maxarr[i] = max(maxarr[i - 1], nums[i])

        for i in range(n - 2, -1, -1):
            minarr[i] = min(minarr[i + 1], nums[i])

        for i in range(n):
            if maxarr[i] - minarr[i] <= k:
                return i

        return -1