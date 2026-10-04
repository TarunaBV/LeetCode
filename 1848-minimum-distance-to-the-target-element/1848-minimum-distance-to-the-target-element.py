class Solution:
    def getMinDistance(self, nums: list[int], target: int, start: int) -> int:
        minn = 99999999
        for i in range(len(nums)):
            if nums[i] == target:
                minn = min(minn, abs(i - start))

        return minn