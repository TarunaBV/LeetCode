class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1

        res = 0

        while l < r:
            wtr = min(height[l], height[r]) * (r - l)
            res = max(wtr, res)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return res