class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        res = left = 0
        freq = defaultdict(int)

        for right, ch in enumerate(s):
            freq[ch] += 1
            while freq[ch] > 2:
                freq[s[left]] -= 1
                left += 1
                
            res = max(res, right - left + 1)

        return res