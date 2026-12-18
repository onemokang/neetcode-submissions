class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        l, r = 0, 1
        
        while r < len(prices):
            price = prices[r] - prices[l]
            max_profit = max(price, max_profit)

            if price < 0:
                l = r
            
            r += 1

        return max_profit
        