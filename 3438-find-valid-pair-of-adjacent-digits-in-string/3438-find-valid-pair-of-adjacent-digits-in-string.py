class Solution:
    def findValidPair(self, s: str) -> str:
        c = Counter(s)
        l = 0
        r = l+1
        
        while r <= len(s) - 1:
            if s[l] != s[r]:
                if (int(s[l]) == c[s[l]]) and (int(s[r]) == c[s[r]]):
                    return s[l]+s[r]
            l += 1
            r += 1

        return ""