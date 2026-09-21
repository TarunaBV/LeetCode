class Solution:
    def countDigits(self, num: int) -> int:
        d = Counter(str(num))
        ans = 0
        for k, v in d.items():
            if num % int(k) == 0:
                ans += v
        return ans