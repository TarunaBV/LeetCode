from collections import Counter
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n = len(s)
        d = Counter(s[:n//2])
        sor = dict(sorted(d.items()))

        left = ""

        for k, v in sor.items():
            left = left + (k * v)

        if n%2 == 0:
            return left + left[::-1]

        return left + s[n//2] + left[::-1]