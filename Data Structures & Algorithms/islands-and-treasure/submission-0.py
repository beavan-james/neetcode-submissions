class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        visited = set()
        ROW, COL = len(grid), len(grid[0])

        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 0:
                    q.append((i,j))

        distance = -1

        while q:
            distance += 1
            curr = len(q)
            for i in range(curr):
                mytup = q.popleft()
                x, y = mytup[0], mytup[1]
                if x < ROW and y < COL and x >= 0 and y >= 0 and grid[x][y] != -1:
                    if (x, y) not in visited:
                        if grid[x][y] == 2147483647:
                            grid[x][y] = distance
                        q.append((x + 1, y))
                        q.append((x - 1, y))
                        q.append((x, y + 1))
                        q.append((x, y - 1))
                        visited.add((x,y))
