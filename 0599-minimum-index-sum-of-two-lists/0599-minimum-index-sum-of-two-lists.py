class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        d = {word: i for i, word in enumerate(list1)}
        minn = float('inf')
        res = []

        for i, word in enumerate(list2):
            if word in d:
                ind_sum = i + d[word]
                if ind_sum < minn:
                    minn = ind_sum
                    res = [word]
                elif ind_sum == minn:
                    res.append(word)
                    
        return res
