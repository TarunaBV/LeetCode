class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        if numOnes > k:
            return k
        
        ans = 0
        while k > 0:
            if numOnes > 0:
                ans += 1
                numOnes -= 1
                k -= 1
            elif numZeros > 0:
                k -= 1
                numZeros -= 1
            else:
                ans -= 1
                k -= 1

        return ans
             
