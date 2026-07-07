class Solution:
    def sumAndMultiply(self, n: int) -> int:
        x_str = "0"
        s = str(n)
        summ = 0

        for i in s:
            if i != '0':
                x_str = x_str + i
                summ += int(i)
        
        x = int(x_str)

        return x * summ