class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        m, n = len(matrix), len(matrix[0])
        self.prefix = [[0] * (n+1) for _ in range(m+1)]

        for i in range(m):
            summ = 0
            for j in range(n):
                summ += matrix[i][j]
                above = self.prefix[i][j+1]
                self.prefix[i+1][j+1] = summ + above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        
        r1, c1, r2, c2 = row1+1, col1+1, row2+1, col2+1

        bottomRight = self.prefix[r2][c2]
        above = self.prefix[r1-1][c2]
        left = self.prefix[r2][c1-1]
        topLeft = self.prefix[r1-1][c1-1]
        
        return bottomRight - above - left + topLeft
# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)