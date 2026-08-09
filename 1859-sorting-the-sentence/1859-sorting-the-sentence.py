class Solution:
    def sortSentence(self, s: str) -> str:
        x = s.split()
        r = [""]*len(x)
        for i in x:
            index = int(i[-1])-1
            r[index] = i[:-1]
        return " ".join(r)