class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        nums = matrix
        m = len(nums)
        n = len(nums[0])
        low = 0
        high = m*n-1

        while low <=high:
            mid = (low + high)//2

            row = mid //n
            col = mid %n

            if nums[row][col]== target:
                return True
            elif nums[row][col] < target:
                low = mid +1
            else:
                high = mid-1
    
        return False

