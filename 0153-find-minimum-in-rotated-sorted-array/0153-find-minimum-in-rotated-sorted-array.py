class Solution:
    def findMin(self, nums: list[int]) -> int:
        low = 0 
        high = len(nums)-1
        if len(nums) ==1:
            return nums[0]

        while low < high:
            mid = (high + low) //2

            if nums[low]<=nums[mid]:
                if nums[mid]>nums[high]:
                    low = mid+1
                else:
                    high = mid
            else:
                high = mid 

        return nums[low]



        