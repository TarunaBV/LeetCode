class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        d = Counter(nums)
        inOnePair = len(nums) // 2
        if len(d) > inOnePair:
            return False
        for k, v in d.items():
            inOnePair -= v//2
        if inOnePair == 0:
            return True
        return False