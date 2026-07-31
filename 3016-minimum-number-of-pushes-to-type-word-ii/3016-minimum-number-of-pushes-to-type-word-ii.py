from collections import Counter
class Solution:
    def minimumPushes(self, word: str) -> int:
        d = Counter(word)
        s = dict(sorted(d.items(), key = lambda x : x[1], reverse = True))

        ans = 0
        if len(s) <= 8:
            for v in s.values():
                ans += v
        elif len(s) > 8 and len(s) <= 16:
            ans += sum(list(s.values())[:8])
            for v in list(s.values())[8:]:
                ans += 2*v
        elif len(s) > 16 and len(s) <= 24:
            ans += sum(list(s.values())[:8])
            ans += 2* sum(list(s.values())[8:16])
            for v in list(s.values())[16:]:
                ans += 3*v
        else:
            ans += sum(list(s.values())[:8])
            ans += 2* sum(list(s.values())[8:16])
            ans += 3* sum(list(s.values())[16:24])
            for v in list(s.values())[24:]:
                ans += 4*v

        return ans