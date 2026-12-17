class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        ROW, COL = len(grid), len(grid[0])

        visited = set()

        def dfs(i,j):
            nonlocal perimeter
            if (i,j) in visited:
                return
            if i < 0 or j < 0 or i >= ROW or j >= COL:
                perimeter += 1
            elif grid[i][j] == 0:
                perimeter += 1
            else:
                visited.add((i,j))
                dfs(i + 1, j)
                dfs(i - 1 ,j)
                dfs(i, j + 1)
                dfs(i, j - 1)
            
        
        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 1:
                    dfs(i,j)
                    break
        return perimeter