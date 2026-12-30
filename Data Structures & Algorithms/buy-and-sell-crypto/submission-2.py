class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0

        buy = prices[0]

        for i in range(1, len(prices)):
            profit = prices[i]-buy
            maxprofit = max(maxprofit, profit)
            if prices[i]<buy:
                buy = prices[i]
        
        return maxprofit