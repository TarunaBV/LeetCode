class Solution:
    def largestOddNumber(self, num: str) -> str:
        rev = num[::-1]
        for i in range(len(rev)):
            if int(rev[i])%2 != 0:
                ans = rev[i:]
                return ans[::-1]
        
        return ""