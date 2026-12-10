class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        result = []
        dic = {}

        for i in range(len(nums)):
            dic[nums[i]] = dic.get(nums[i],0)+1
            if dic[nums[i]] > 1:
                result.append(nums[i])
            
        return result

        