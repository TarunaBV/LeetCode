from collections import Counter
class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        d = Counter(moves)
        if d['L'] > d['R']:
            d['L'] += d['_']
        else:
            d['R'] += d['_']
        
        return abs(d['L'] - d['R'])