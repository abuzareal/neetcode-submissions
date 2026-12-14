class Solution:
    def isValidSudoku(self, matrix: List[List[str]]) -> bool:
        row_set = set()
        column_set = set()
        sub_set = set()
        for i in range(len(matrix)):
            row_set.clear()
            column_set.clear()
            for j in range(len(matrix[i])):
                if matrix[i][j] == ".":
                    continue
                if matrix[i][j] in row_set:
                    return False
                else:
                    row_set.add(matrix[i][j])
                

        for i in range(len(matrix)):
            column_set.clear()
            for j in range(len(matrix[i])):
                if matrix[j][i] == ".":
                    continue
                if matrix[j][i] in column_set:
                    return False
                else:
                    column_set.add(matrix[j][i])

        for k in range(9):
            sub_set.clear()
            for i in range(3):
                for j in range(3):
                    row = (k // 3) * 3 + i
                    col = (k % 3) * 3 + j
                    if matrix[row][col] == ".":
                        continue
                    if matrix[row][col] in sub_set:
                        return False
                    else:
                        sub_set.add(matrix[row][col])
        return True
                    
                