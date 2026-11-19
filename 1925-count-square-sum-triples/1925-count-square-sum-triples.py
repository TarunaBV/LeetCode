class Solution:
    def countTriples(self, n: int) -> int:
        ans = 0
        for i in range(1, n+1):
            for j in range(1, n+1):
                a = sqrt(i**2 + j**2)
                if a.is_integer() and  a <= n:
                    ans += 1

        return ans