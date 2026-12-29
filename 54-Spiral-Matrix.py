class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        arr = []
        i_start = 0
        i_end = len(matrix) - 1
        j_start = 0
        j_end = len(matrix[0]) - 1    
        while i_start <= i_end and j_start <= j_end:
            for j in range(j_start, j_end + 1):
                arr.append(matrix[i_start][j])
            i_start += 1    
            for i in range(i_start, i_end + 1):
                arr.append(matrix[i][j_end])
            j_end -= 1      
            if i_start <= i_end:
                for j in range(j_end, j_start - 1, -1):
                    arr.append(matrix[i_end][j])
                i_end -= 1        
            if j_start <= j_end:
                for i in range(i_end, i_start - 1, -1):
                    arr.append(matrix[i][j_start])
                j_start += 1            
        return arr