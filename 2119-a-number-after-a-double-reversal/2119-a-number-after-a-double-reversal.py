class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        if num == 0:
            return True

        rev1 = str(num)[::-1].lstrip("0")
        rev2 = rev1[::-1]
        if int(rev2) == num:
            return True
        return False