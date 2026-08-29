class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        ls = []
        rs = []
        res = []

        for i in range(len(nums)):
            if i == (len(nums) -1):
                ls.append(0)
            else:
                ls.append(sum(nums[i+1:]))
            if i == 0:
                rs.append(0)
            else:
                rs.append(sum(nums[:i]))

        for i in range(len(nums)):
            res.append(abs(ls[i] - rs[i]))
        
        return res