class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        def isEven(n):
            if n % 2 == 0:
                return True
            return False
        def isOdd(n):
            if n % 2 == 1:
                return True
            return False

        res = []
        for i in range(len(nums)):
            cnt = 0
            for j in range(i+1, len(nums)):
                if isEven(nums[i]) and isOdd(nums[j]):
                    cnt += 1
                elif isOdd(nums[i]) and isEven(nums[j]):
                    cnt += 1
            res.append(cnt)

        return res
            