class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        ans = 0
        for x in range(n + k + 1):
            if abs(n - x) <= k and n & x == 0:
                ans += x
        return ans