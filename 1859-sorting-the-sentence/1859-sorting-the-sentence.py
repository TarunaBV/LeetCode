class Solution:
    def sortSentence(self, s: str) -> str:
        l = s.split(" ")
        words = [""]*len(l)

        for word in l:
            pos = int(word[-1]) - 1
            words[pos] = word[:-1]

        return " ".join(words)