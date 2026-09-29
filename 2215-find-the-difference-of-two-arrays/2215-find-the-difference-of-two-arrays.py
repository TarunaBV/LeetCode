class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        ans = [0,0]
        ans[0] = list(set(nums1).union(set(nums2)) - set(nums2))
        ans[1] = list(set(nums1).union(set(nums2)) - set(nums1))
        return ans