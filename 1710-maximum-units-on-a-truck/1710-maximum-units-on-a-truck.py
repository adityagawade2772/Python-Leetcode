class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key = lambda x : x[1])
        collected =0
        boxes = 0

        for i in range(len(boxTypes)-1,-1,-1):
            box =0
            while box< boxTypes[i][0] and boxes<truckSize:
                collected += boxTypes[i][1]
                box+=1 
                boxes +=1
        return collected