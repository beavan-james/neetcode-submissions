class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROW = [-1 for _ in range(len(matrix))]
        COL = [-1 for _ in range(len(matrix[0]))]
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    ROW[i] = 0
                    COL[j] = 0
        for i in range(len(ROW)):
            if ROW[i] == 0:
                for j in range(len(matrix[0])):
                    matrix[i][j] = 0
        for j in range(len(COL)):
            if COL[j] == 0:
                for i in range(len(matrix)):
                    matrix[i][j] = 0