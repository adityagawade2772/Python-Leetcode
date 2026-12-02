class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        
        
        while low<high:
            totalw = 0
            day = 1
            mid = (low+high)//2


            for w in weights:
                
                if totalw + w > mid:
                    day += 1
                    totalw = w
                
                else:
                    totalw += w
            
            if day <= days:
                high =mid
                

            else:
                low = mid +1

        return low

            


                    
                


