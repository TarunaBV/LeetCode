class Solution:
    def minSubsequence(self, nums: list[int]) -> list[int]:
        nums.sort(reverse= True)

        tot = sum(nums)
        curr = 0
        res = []

        for i in nums:
            curr += i
            res.append(i)

            if curr > tot - curr:
                return res