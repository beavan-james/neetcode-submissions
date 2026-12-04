class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        curr = []
        def backtrack(x, i):
            if i > k:
                return
            if i == k:
                res.append(curr.copy())
            for j in range(x + 1, n + 1):
                curr.append(j)
                backtrack(j, i + 1)
                curr.pop()
        backtrack(0, 0)
        return res