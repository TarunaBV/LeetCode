class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        flag = 0
        alt = [0]
        for i in gain:
            flag += i
            alt.append(flag)
        
        return max(alt)