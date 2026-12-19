class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])

        dp = [[-1 for _ in range(COL)] for _ in range(ROW)]

        def dfs(i,j):
            if i == (ROW - 1) and j == (COL - 1):
                return grid[i][j]
            if i >= ROW or j >= COL:
                return math.inf
            if dp[i][j] != -1:
                return dp[i][j]
                
            dp[i][j] = grid[i][j] + min(dfs(i + 1, j), dfs(i, j + 1))

            return dp[i][j]  

        return dfs(0,0)
