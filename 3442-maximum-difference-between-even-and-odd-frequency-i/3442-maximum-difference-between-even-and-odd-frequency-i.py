from collections import Counter
class Solution:
    def maxDifference(self, s: str) -> int:
        count = Counter(s)
        a = 0
        b = inf
        for v in count.values():
            if v % 2 == 0:
                b = min(b, v)

            else:
                a = max(a, v)

        return a - b