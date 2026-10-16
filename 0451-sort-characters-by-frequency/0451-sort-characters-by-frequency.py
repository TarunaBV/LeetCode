class Solution:
    def frequencySort(self, s: str) -> str:
        d = Counter(s)
        sor_d = dict(sorted(d.items(), key = lambda x: -x[1]))
        
        ans = []
        for k, v in sor_d.items():
            ans.append(k*v)

        return "".join(ans)