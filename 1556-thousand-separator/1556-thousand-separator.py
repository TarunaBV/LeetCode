class Solution:
    def thousandSeparator(self, n: int) -> str:
        s = ""
        count = 0
        if n<1000:
            return str(n)
        while n > 0:
            digit = n%10
            s = str(digit) + s
            count+=1
            n//=10            
            if count == 3 and n>0:
                s = "." + s
                count = 0
        return s