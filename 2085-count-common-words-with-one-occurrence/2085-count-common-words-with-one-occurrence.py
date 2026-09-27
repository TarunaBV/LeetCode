class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        w1 = Counter(words1)
        w2 = Counter(words2)

        cnt = 0

        for k, v in w1.items():
            if v == 1:
                if w2[k] == 1:
                    cnt += 1

        return cnt