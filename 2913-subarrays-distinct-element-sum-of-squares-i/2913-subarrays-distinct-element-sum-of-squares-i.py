class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        res = 0
        n = len(nums)

        for i in range(n):
            st = set()
            for j in range(i,n):
                st.add(nums[j])
                x = len(st)
                res += x**2

        return res