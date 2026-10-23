class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        nums = sorted(nums, reverse = True)
        s = set()
        ans = []
        for i in nums:
            if k == 0:
                break
            if i not in s:
                s.add(i)
                ans.append(i)
                k -= 1

        return ans