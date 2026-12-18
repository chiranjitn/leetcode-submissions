class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = j = 0
        for i in range (len(nums)):
            if nums[i] != 0:

                nums[i],nums[j] = nums[j],nums[i]

                i += 1
                j += 1