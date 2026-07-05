class Solution:
    def convertDateToBinary(self, date: str) -> str:
        y,m,d = map(int, date.split('-'))
        ybin = bin(y)[2:]
        mbin = bin(m)[2:]
        dbin = bin(d)[2:]
        return ybin + '-' + mbin + '-' + dbin