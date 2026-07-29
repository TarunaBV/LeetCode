class Solution:
    def getSmallestString(self, s: str) -> str:
        s = list(s)

        l = 0
        r = 1

        while r < len(s):
            if s[l] > s[r] and (ord(s[r]) - ord(s[l]))%2 == 0:
                s[l], s[r] = s[r], s[l]
                break
            r += 1
            l += 1

        return "".join(s)