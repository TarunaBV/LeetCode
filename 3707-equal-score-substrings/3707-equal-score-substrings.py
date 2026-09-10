class Solution:
    def scoreBalance(self, s: str) -> bool:
        d = {}
        for i in s:
            d[i] = d.get(i, 0) + ord(i) - ord("a") + 1
        
        tot = sum(d.values())
        pre = 0

        for i in s:
            pre += ord(i) - ord('a') + 1
            if 2*pre == tot:
                return True
        return False