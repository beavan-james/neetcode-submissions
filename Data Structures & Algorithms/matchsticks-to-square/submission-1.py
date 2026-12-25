class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        mysum = sum(matchsticks)
        matchsticks.sort(reverse=True)
        if mysum % 4 != 0:
            return False
        target = mysum // 4
        def dfs(a, b, c, d, i):
            if a == target and b == target and c == target and d == target:
                return True
            if a > target or b > target or c > target or d > target:
                return False
            if i >= len(matchsticks):
                return False
            return dfs(a + matchsticks[i], b, c, d, i + 1) or dfs(a, b + matchsticks[i], c, d, i + 1) or dfs(a, b, c + matchsticks[i], d, i + 1) or dfs(a, b, c, d + matchsticks[i], i + 1)
        return dfs(0, 0, 0, 0, 0)
