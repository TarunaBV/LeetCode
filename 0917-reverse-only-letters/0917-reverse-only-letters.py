class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        l = []
        for i in s[::-1]:
            if i.isalpha():
                l.append(i)

        ans = []
        ptr = 0
        for i in s:
            if i.isalpha():
                ans.append(l[ptr])
                ptr += 1
            else:
                ans.append(i)

        return "".join(ans)
            