class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digit_sum = 0
        digit_product = 1 
        num = n
        
        while num > 0:
            rem = num % 10
            digit_sum += rem
            digit_product *= rem
            num //= 10
        
        return n % (digit_product + digit_sum) == 0
            