class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # dp[i] = max profit at day i
        buy = [0] * len(prices)
        sell = [0] * len(prices)
        buy[0] = -prices[0]
        
        # buy: max profit after day i = max(buy[i - 1], sell[i - 1] - prices[i])
        # sell: max profit after day i = max(sell[i - 1], buy[i - 1] + prices[i])
        for i in range(1, len(prices)):
            buy[i] = max(buy[i - 1], sell[i - 1] - prices[i])
            sell[i] = max(sell[i - 1], buy[i - 1] + prices[i])
        
        return sell[len(prices) - 1]