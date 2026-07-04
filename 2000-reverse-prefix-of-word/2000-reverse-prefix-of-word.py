class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        for i in range(len(word)):
            if word[i] == ch:
                res = word[:i+1]
                return res[::-1] + word[i+1:]
        
        return word
        