class Solution:
    def minElement(self, nums: List[int]) -> int:
        res = 99999999
        for i in range(len(nums)):
            s = str(nums[i])
            ans = 0
            for j in s:
                ans += int(j)
            res = min(res, ans)
            
        return res