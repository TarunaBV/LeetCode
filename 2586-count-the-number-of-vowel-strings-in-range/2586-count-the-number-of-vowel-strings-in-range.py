class Solution:
    def vowelStrings(self, words: list[str], left: int, right: int) -> int:
        words = words[left : right+1]
        ans = 0
        for word in words:
            if word[0] in "aeiou" and word[-1] in "aeiou":
                ans += 1

        return ans