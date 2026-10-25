class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        freq = Counter(str(n))
        ans = 0
        for k, v in freq.items():
            ans += (int(k)*v)

        return ans