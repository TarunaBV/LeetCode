class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i, x in enumerate(nums):
            summ = 0
            while x > 0:
                rem = x % 10
                x //= 10
                summ += rem
            if summ == i:
                return i
        
        return -1