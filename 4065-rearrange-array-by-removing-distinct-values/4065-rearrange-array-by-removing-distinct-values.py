class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        ans = []
        while len(nums) > 0:
            dis = set(nums)
            ans.extend(sorted(dis))
            for i in set(dis):
                nums.remove(i)
            
        return ans