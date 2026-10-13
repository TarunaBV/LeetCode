class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        n = x
        summ = 0
        while n > 0:
            summ += n % 10
            n //= 10

        if x % summ == 0:
            return summ
        else:
            return -1