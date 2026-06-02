class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low = 0
        n = len(matrix) # 3
        m = len(matrix[0]) # 4
        high = n * m - 1

        while low <= high:
            mid = (high + low) // 2

            element = matrix[mid // m][mid % m]
            if element < target:
                low = mid + 1
            elif element > target:
                high = mid -1
            else:
                return True
        return False