class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        n = len(nums)
        summ = sum(nums)
        ans = 0
        for i in nums:
            avg = summ / n
            if i > avg:
                ans += 1
            summ -= i
            n -= 1

        return ans