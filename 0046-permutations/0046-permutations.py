class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        ans = []
        path = []
        used = [False] * len(nums)

        def backtrack():

            # Base case
            if len(path) == len(nums):
                ans.append(path.copy())
                return

            # Try every element
            for i in range(len(nums)):

                if used[i]:
                    continue

                # Choose
                path.append(nums[i])
                used[i] = True

                # Explore
                backtrack()

                # Undo choice
                path.pop()
                used[i] = False

        backtrack()

        return ans