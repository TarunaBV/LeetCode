class Solution:
    def removeZeros(self, n: int) -> int:
        s = str(n)
        r = s.replace("0","")
        return int(r)