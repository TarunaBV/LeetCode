class Solution:
    def dayOfYear(self, date: str) -> int:
        year, mon, day = map(int, date.split('-'))
        months = [31,28,31,30,31,30,31,31,30,31,30,31]
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            months[1] = 29

        days = sum(months[:mon-1]) + day

        return days