class Solution:
    def maxArea(self, height: list[int]) -> int:
        low = 0
        high = len(height)-1
        maxstore = 0
        while low<high:
            h = min(height[low],height[high])
            l = high - low
            ans = l* h
            maxstore = max(ans,maxstore)
            if height[low] < height[high]:
                low +=1
            else:
                high -= 1
        
        return maxstore



         

        