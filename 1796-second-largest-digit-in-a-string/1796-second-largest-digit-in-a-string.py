class Solution:
    def secondHighest(self, s: str) -> int:
        arr = set()
        for i in s:
            if i.isdigit() and int(i) not in arr:
                arr.add(int(i))
        
        arr = sorted(list(arr))
        if len(arr) >= 2:
            return arr[-2]
        
        return -1