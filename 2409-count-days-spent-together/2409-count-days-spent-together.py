class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        start = max(arriveAlice, arriveBob)
        end = min(leaveAlice, leaveBob)

        if start > end:
            return 0

        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        sM, sD = map(int, start.split("-"))
        eM, eD = map(int, end.split("-"))
        return (sum(days[:eM - 1]) + eD) - (sum(days[:sM - 1]) + sD) + 1