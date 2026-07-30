class Solution:
    def scoreDifference(self, nums: List[int]) -> int:
        s1 = 0
        s2 = 0
        a1 = True
        a2 = False

        for i, v in enumerate(nums):
            if v % 2 == 1:
                a1, a2 = a2, a1
            if (i+1) % 6 == 0:
                a1, a2 = a2, a1
            
            if a1:
                s1 += v
            else:
                s2 += v
        
        print(s1)
        print(s2)
        return s1 - s2