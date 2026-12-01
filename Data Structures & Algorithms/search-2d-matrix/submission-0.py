class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        ncols = len(matrix[0])
        nrows = len(matrix)
        right = ncols * nrows - 1

        while left <= right:
            middle = (left + right) // 2
            if target > matrix[middle // ncols][middle % ncols]:
                left = middle + 1
            elif target < matrix[middle // ncols][middle % ncols]:
                right = middle - 1
            else:
                return True
        
        return False