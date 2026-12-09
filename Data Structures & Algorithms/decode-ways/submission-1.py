class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == "0":
            return 0

        memo: dict[int, int] = {}

        def dfs(index: int) -> int:
            if index == len(s):
                return 1
            if s[index] == "0":
                return 0
            if index in memo:
                return memo[index]

            ways = dfs(index + 1)
            if index + 1 < len(s) and 10 <= int(s[index : index + 2]) <= 26:
                ways += dfs(index + 2)

            memo[index] = ways
            return ways

        return dfs(0)