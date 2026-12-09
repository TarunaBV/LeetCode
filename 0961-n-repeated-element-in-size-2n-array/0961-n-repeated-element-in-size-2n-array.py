class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        d = Counter(nums)
        for k, v in d.items():
            if v > 1:
                return k