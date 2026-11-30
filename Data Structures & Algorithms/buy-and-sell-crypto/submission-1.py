class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = left = 0
        for right, price in enumerate(prices):
            if prices[left] < price:
                best = max(best, price-prices[left])
            else:
                left = right
        return best