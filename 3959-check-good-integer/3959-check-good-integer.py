class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        dSum = 0
        dSquare = 0
        while n > 0:
            rem = n % 10
            dSum += rem
            dSquare += rem**2
            n //= 10

        return dSquare - dSum >= 50