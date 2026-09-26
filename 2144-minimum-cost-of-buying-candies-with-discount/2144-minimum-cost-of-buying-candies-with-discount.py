class Solution:
    def minimumCost(self, cost: list[int]) -> int:
        c = sorted(cost, reverse = True)
        n = len(c)

        if n == 1 :
            return c[0]
        elif n <= 3:
            return c[0] + c[1]
        
        summ = sum(c)
        for i in range(2, n, 3):
            summ -= c[i]
        
        return summ