class Solution:
    def removeStars(self, s: str) -> str:
        st = []
        top = -1
        for i in s:
            if i != '*':
                st.append(i)
                top += 1
            else:
                st.pop(top)
                top -= 1

        ans = "".join(st)

        return ans