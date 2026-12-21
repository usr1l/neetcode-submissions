class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        lowest_price = prices[0]

        for i in range(len(prices)):
            curr_price = prices[i]
            max_profit = max(curr_price - lowest_price, max_profit)
            lowest_price = min(lowest_price, curr_price)

        return max_profit
