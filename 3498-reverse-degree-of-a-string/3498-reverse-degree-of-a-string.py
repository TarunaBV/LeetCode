class Solution:
    def reverseDegree(self, s: str) -> int:
        ans = 0
        for i, x in enumerate(s):
            ans += (ord('z') - ord(x) + 1) * (i + 1)
        return ans