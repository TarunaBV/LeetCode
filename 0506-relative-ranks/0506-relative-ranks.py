class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        sor = sorted(score, reverse = True)
        arr = []
        for i in score:
            arr.append(sor.index(i) + 1)
        
        ans = []
        for v in arr:
            if v == 1:
                ans.append("Gold Medal")
            elif v == 2:
                ans.append("Silver Medal")
            elif v == 3:
                ans.append("Bronze Medal")
            else:
                ans.append(str(v))

        return ans