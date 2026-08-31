class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        rem = k % len(s)
        return s[rem:] + s[:rem]