from collections import Counter
class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        d = Counter(nums)
        ans = 0
        for k,v in d.items():
            if v == 1:
                ans += k
        return ans