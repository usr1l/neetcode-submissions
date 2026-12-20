class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        lowest_price = prices[0]

        for num in prices:
            lowest_price = min(num, lowest_price)
            max_profit = max(num - lowest_price, max_profit)

        return max_profit

