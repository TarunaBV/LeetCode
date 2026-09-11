class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        d = Counter(digits)

        res = 0
        for n in range(100, 1000, 2):
            i, r = divmod(n, 100)
            j, k = divmod(r, 10)
            res += d[i] > 0 and d[j] > (i == j) and d[k] > (i == k) + (j == k)

        return res