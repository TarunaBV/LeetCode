class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        w = sentence.split(" ")
        for i, v in enumerate(w):
            if v.startswith(searchWord):
                return i + 1
        
        return -1