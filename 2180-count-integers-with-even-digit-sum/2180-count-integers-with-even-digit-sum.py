class Solution:
    def countEven(self, num: int) -> int:
        def chk_even(n):
            summ = 0
            while n > 0:
                rem = n % 10
                summ += rem
                n //= 10
            if summ % 2 == 0:
                return True
            else:
                return False

        cnt = 0
        for i in range(1, num+1):
            if chk_even(i):
                cnt += 1

        return cnt