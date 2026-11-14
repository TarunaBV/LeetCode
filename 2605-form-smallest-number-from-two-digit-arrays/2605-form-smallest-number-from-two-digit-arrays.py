class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        for i in sorted(nums1):
            if i in nums2:
                return i
        minx = min(nums1)
        miny = min(nums2)
        return min(minx, miny)*10 + max(minx, miny)