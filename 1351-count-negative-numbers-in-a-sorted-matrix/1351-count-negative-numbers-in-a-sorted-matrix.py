import numpy as np
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        arr = np.array(grid)
        count = np.sum(arr < 0)
        return int(count)
