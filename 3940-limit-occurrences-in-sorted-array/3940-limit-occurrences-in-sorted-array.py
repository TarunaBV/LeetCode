class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        d = {}
        res = []
        for i in nums:
            if i not in d:
                d[i] = 1
                res.append(i)
            elif d[i] < k:
                d[i] += 1
                res.append(i)
        return res