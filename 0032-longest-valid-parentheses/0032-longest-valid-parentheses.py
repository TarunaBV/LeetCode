class Solution:
    def longestValidParentheses(self, s: str) -> int:
        st = [-1]
        maxx = 0
        for i in range(len(s)):
            if s[i] == '(':
                st.append(i)
            else:
                st.pop()
                if len(st) == 0:
                    st.append(i)
                else:
                    maxx = max(maxx, i - st[-1])

        return maxx