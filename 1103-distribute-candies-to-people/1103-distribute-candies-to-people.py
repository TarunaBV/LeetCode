class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> List[int]:
        res = [0]*num_people
        now = 1
        while candies > 0:
            for i in range(num_people):
                if now > candies:
                    res[i] += candies
                    candies = 0
                else:
                    res[i] += now
                    candies -= now
                    now += 1

        return res