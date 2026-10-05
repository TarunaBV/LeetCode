class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        m = len(word1)
        n = len(word2)
        l = []

        if m >= n:
            for i in range(n):
                l.append(word1[i])
                l.append(word2[i])
            l.append(word1[n:])

        else:
            for i in range(m):
                l.append(word1[i])
                l.append(word2[i])
            l.append(word2[m:])

        return "".join(l)