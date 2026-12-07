class Solution:
    def isBalanced(self, num: str) -> bool:
        even = 0
        odd = 0
        n = int(num)
        while n > 0:
            even += n % 10
            n //= 10
            odd += n % 10
            n //= 10

        return even == odd            