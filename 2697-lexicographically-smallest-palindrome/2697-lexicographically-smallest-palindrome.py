class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        l = 0
        r = len(s) - 1
        ans = [0]*len(s)
        while l <= r:
            if ord(s[l]) < ord(s[r]):
                ans[l] = s[l]
                ans[r] = s[l]
            elif ord(s[r]) < ord(s[l]):
                ans[l] = s[r]
                ans[r] = s[r]
            else:
                ans[l] = s[l]
                ans[r] = s[r]

            l += 1
            r -= 1
        
        return ''.join(ans)