class Solution:
    def countMonobit(self, n: int) -> int:
        if n == 0:
            return 1
        elif n >= 1023:
            return 11
        elif n >= 511:
            return 10
        elif n >= 255:
            return 9
        elif n >= 127:
            return 8
        elif n >= 63:
            return 7
        elif n >= 31:
            return 6
        elif n >= 15:
            return 5
        elif n >= 7:
            return 4
        elif n >= 3:
            return 3
        elif n >= 1:
            return 2