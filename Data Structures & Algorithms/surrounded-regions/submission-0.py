class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROW, COL = len(board), len(board[0])
        matrix = [[False] * COL for _ in range(ROW)]

        def dfs(i, j):
            if i < 0 or j < 0 or i >= ROW or j >= COL:
                return
            elif matrix[i][j] or board[i][j] == "X":
                return
            matrix[i][j] = True
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        def dfs2(i, j):
            if i < 0 or j < 0 or i >= ROW or j >= COL:
                return
            elif matrix[i][j] == True or board[i][j] == "X":
                return
            board[i][j] = "X"
            dfs2(i + 1, j)
            dfs2(i - 1, j)
            dfs2(i, j + 1)
            dfs2(i, j - 1)

        for i in range(COL):
            if board[0][i] == "O":
                dfs(0, i)
        for i in range(COL):
            if board[ROW - 1][i] == "O":
                dfs(ROW- 1, i)
        for i in range(ROW):
            if board[i][0] == "O":
                dfs(i, 0)
        for i in range(ROW):
            if board[i][COL - 1] == "O":
                dfs(i, COL - 1)

        for i in range(ROW):
            for j in range(COL):
                if board[i][j] == "O" and matrix[i][j] == False:
                    board[i][j] = "X"