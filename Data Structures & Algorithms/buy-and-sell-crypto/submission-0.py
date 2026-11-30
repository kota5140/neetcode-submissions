class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = left = 0
        for right, price in enumerate(prices):
            if prices[left] < prices[right]:
                best = max(best, prices[right]-prices[left])
            elif prices[left] > prices[right]:
                left = right
        return best