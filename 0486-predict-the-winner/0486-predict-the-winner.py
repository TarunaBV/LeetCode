class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        tot = sum(nums)

        def getPlayer1Max(player1, start, end, turn):
            if start > end:
                return player1

            if turn:
                l = getPlayer1Max(player1 + nums[start], start + 1, end, False)
                r = getPlayer1Max(player1 + nums[end], start, end - 1, False)
                return max(l, r)
            else:
                l = getPlayer1Max(player1, start + 1, end, True)
                r = getPlayer1Max(player1, start, end - 1, True)
                return min(l, r)

        playerOneMax = getPlayer1Max(0, 0, len(nums) - 1, True)

        if tot % 2:
            return playerOneMax >= (tot + 1) // 2
        return playerOneMax >= tot // 2