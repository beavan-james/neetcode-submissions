class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n, s = len(s1), len(s2), len(s3)
        if (m + n) != s:
            return False

        dp = [[-1 for _ in range(n + 1)] for _ in range(m + 1)]

        def dfs(i, j):
            if i == m and j == n:
                return True
            
            k = i + j

            if dp[i][j] != - 1:
                return dp[i][j]

            ans = False

            if i < len(s1):
                if s1[i] == s3[k]:
                    if dfs(i + 1, j):
                        ans = True
            if not ans:
                if j < len(s2):
                    if s2[j] == s3[k]:
                        if dfs(i, j + 1):
                            ans = True
            dp[i][j] = ans
            return ans

        return dfs(0, 0)