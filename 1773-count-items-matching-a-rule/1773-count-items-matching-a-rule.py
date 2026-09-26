class Solution:
    def countMatches(self, items: List[List[str]], ruleKey: str, ruleValue: str) -> int:
        if ruleKey == "type":
            x = 0
        elif ruleKey == "color":
            x = 1
        else:
            x = 2

        cnt = 0
        for i in range(len(items)):
            if items[i][x] == ruleValue:
                cnt += 1

        return cnt