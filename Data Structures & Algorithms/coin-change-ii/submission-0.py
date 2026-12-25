class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[-1] * (amount + 1) for _ in range(len(coins))]

        def dfs(i, mysum):
            if mysum == amount:
                return 1
            if mysum > amount or i >= len(coins):
                return 0
            if dp[i][mysum] != -1:
                return dp[i][mysum]

            # Choice 1: Include coins[i] (stay at index i)
            # Choice 2: Skip coins[i] (move to index i + 1)
            dp[i][mysum] = dfs(i, mysum + coins[i]) + dfs(i + 1, mysum)
            return dp[i][mysum]

        return dfs(0, 0)
