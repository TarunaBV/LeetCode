class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        min_ind = nums.index(min(nums))
        max_ind = nums.index(max(nums))
        n = len(nums)
        l = min(min_ind, max_ind)
        r = max(min_ind, max_ind)

        front = r + 1
        back = n - l
        frontBack = (l + 1) + (n - r)

        return min(front, back, frontBack)