class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        l = sentence.split(" ")
        a = "a"
        for i, v in enumerate(l):
            if v[0].lower() in "aeiou":
                l[i] = v + "ma" + a
            else:
                l[i] = v[1:] + v[0] + "ma" + a
            a += "a"

        return " ".join(l)