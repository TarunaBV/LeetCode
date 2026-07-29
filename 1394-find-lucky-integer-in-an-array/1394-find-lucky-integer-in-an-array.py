from collections import Counter
class Solution:
    def findLucky(self, arr: List[int]) -> int:
        d = Counter(arr)
        sor = dict(sorted(d.items(), reverse = True))

        for k, v in sor.items():
            if k == v:
                return k

        return -1