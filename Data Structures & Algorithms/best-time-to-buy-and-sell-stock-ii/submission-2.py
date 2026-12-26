class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # dp[i] = max profit at day i
        # base cases (no need for full arrays, only most recent value)
        # currBuy = -prices[0]
        # currSell = 0
        
        # # buy: max profit after day i = max(buy[i - 1], sell[i - 1] - prices[i])
        # # sell: max profit after day i = max(sell[i - 1], buy[i - 1] + prices[i])
        # for i in range(1, len(prices)):
        #     currBuy = max(currBuy, currSell - prices[i])
        #     currSell = max(currSell, currBuy + prices[i])
        
        # return currSell


        # greedy solution - since same day buy and sell is allowed, greedy works
        maxProfit = 0
        l, r = 0, 1
        while l < len(prices) and r < len(prices):
            if prices[r] > prices[l]:
                maxProfit += prices[r] - prices[l]
                r += 1
            l += 1
            if l == r:
                r += 1
        
        return maxProfit






