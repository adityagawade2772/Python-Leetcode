class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dict = {}
        n = len(nums)
        req = n//2
        for i in range(n):
            dict[nums[i]]= dict.get(nums[i],0)+1
            if dict[nums[i]]== req+1:
                return nums[i]
            
        