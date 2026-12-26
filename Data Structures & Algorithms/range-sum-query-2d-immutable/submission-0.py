class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.rows, self.cols = len(matrix), len(matrix[0])
        self.prefixSums = [[0] * (self.cols + 1) for _ in range(self.rows + 1)]

        for i in range(self.rows):
            prefix = 0
            for j in range(self.cols):
                prefix += matrix[i][j] # computing prefix for this row
                # adding prefix from above row to get total amount from above and left
                self.prefixSums[i + 1][j + 1] = prefix + self.prefixSums[i][j + 1] 


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1
        bottomRight = self.prefixSums[row2][col2]
        above = self.prefixSums[row1 - 1][col2]
        left = self.prefixSums[row2][col1 - 1]
        topLeft = self.prefixSums[row1 - 1][col1 - 1]
        return bottomRight - above - left + topLeft



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)