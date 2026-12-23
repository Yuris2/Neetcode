class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1
        row = 0

        while top <= bottom:
            m = (top + bottom) // 2

            if matrix[m][0] > target:
                bottom = m - 1
            elif matrix[m][-1] < target:
                top = m + 1
            else:
                row = m
                break
        
        left, right = 0, len(matrix[0]) - 1

        while left <= right:
            m = (left + right) // 2

            if matrix[row][m] > target:
                right = m - 1
            elif matrix[row][m] < target:
                left = m + 1
            else:
                return True
        
        return False
        

        


        