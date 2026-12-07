class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        l, r = 0, 1
        profit = 0
        while l < len(prices) and r < len(prices):
            profit = max(profit, prices[r]-prices[l])

            if prices[l] > prices[r]:
                l = r
            r += 1

        return profit