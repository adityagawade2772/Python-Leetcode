class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        high = sum(nums)
        low = max(nums)

        while low < high:
            mid = low + (high-low) //2
            addi = 0
            count = 1

            for n in nums:
                if addi + n > mid:
                    count += 1
                    addi = n
                else:
                    addi +=n

            if count <= k :
                high = mid

            else:
                low = mid +1
            
        return low
                

        