class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seta = set()
        for i in range(len(nums)):
            if nums[i] in seta :
                return True
            seta.add(nums[i])
        return False

        