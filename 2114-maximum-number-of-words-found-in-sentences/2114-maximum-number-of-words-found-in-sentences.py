class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        res =  0
        for i in sentences:
            words = i.split(" ")
            res = max(res, len(words))

        return res