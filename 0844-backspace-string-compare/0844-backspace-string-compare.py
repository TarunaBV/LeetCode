class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def rem(s):
            st = []
            for i in s:
                if i == '#' and st:
                    st.pop()
                elif i != '#':
                    st.append(i)
            return st

        return rem(s) == rem(t)        