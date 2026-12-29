class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        temp = []
        for j in range(len(matrix[0])):
            new_row = []
            for i in range(len(matrix) - 1, -1, -1):
                new_row.append(matrix[i][j])
            temp.append(new_row)

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                matrix[i][j] = temp[i][j]
        
    
        