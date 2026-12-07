class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [1]*n

        prefix = 1
        sufix = 1
        for i in range(n):
            ans[i]= prefix
            prefix *= nums[i]
        
        for j in range(n-1,-1,-1):
            ans[j] *= sufix 
            sufix *= nums[j]
        
        return ans
        