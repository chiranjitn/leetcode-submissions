class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        min_num = float('inf')

        for i in prices:
            if i < min_num:
                min_num = i

            profit = i - min_num

            if profit > max_profit:
                max_profit = profit

        return (max_profit or 0)
