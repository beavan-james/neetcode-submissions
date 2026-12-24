class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[-1] * 2 for _ in range(len(prices))]

        def dfs(i, canBuy):
            if i >= len(prices):
                return 0
            
            state = 1 if canBuy else 0

            if dp[i][state] != -1:
                return dp[i][state]
            
            if canBuy:
                buy = dfs(i + 1, False) - prices[i]
                skip = dfs(i + 1, True)
                dp[i][state] = max(buy, skip)
            else:
                sell = dfs(i + 2, True) + prices[i]
                hold = dfs(i + 1, False)
                dp[i][state] = max(sell, hold)
            return dp[i][state]
        return dfs(0, True)