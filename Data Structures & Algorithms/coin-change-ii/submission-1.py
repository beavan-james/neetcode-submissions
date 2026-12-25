class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[-1] * (amount + 1) for _ in range(len(coins))]

        def dfs(i, mysum):
            if mysum == amount:
                return 1
            if mysum > amount:
                return 0
            if dp[i][mysum] != -1:
                return dp[i][mysum]

            count = 0
            # Start at index `i` so we never pick earlier coins again
            for j in range(i, len(coins)):
                count += dfs(j, mysum + coins[j])
                
            dp[i][mysum] = count
            return count

        return dfs(0, 0)
