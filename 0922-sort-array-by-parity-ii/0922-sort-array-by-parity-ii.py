class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        l = 0
        r = 1
        while l < len(nums)-1:
            if l % 2 == 0:
                if nums[l] % 2 == 1:
                    while r < len(nums)-1:
                        if nums[r] % 2 == 0:
                            nums[l], nums[r] = nums[r], nums[l]
                            break
                        r += 1
            else:
                if nums[l] % 2 == 0:
                    while r < len(nums)-1:
                        if nums[r] % 2 == 1:
                            nums[l], nums[r] = nums[r], nums[l]
                            break
                        r += 1

            l += 1

        return nums