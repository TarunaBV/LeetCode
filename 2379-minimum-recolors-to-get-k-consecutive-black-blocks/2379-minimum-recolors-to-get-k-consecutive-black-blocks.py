class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        r = k - 1
        w = 99999999
        while r < len(blocks):
            w = min(blocks[l:r+1].count('W'), w)
            l += 1
            r += 1
        
        return w