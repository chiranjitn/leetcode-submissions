class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum = 0
        for i in range(0, k):
            sum = sum + nums[i]
            max_sum = sum

        for i in range(k, len(nums)):
            sum = sum + nums[i] - nums[i - k]

            if sum > max_sum:
                max_sum = sum
        
        return max_sum / k
