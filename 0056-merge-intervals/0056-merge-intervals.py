class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda x:x[0])
        result = []
        n = len(intervals)
        start = intervals[0][0]
        end = intervals[0][1]
        for i in range(1,n):
            if intervals[i][0]<=end:
                end = max(end, intervals[i][1])
            else:
                result.append([start,end])
                start = intervals[i][0]
                end = intervals[i][1]
        
        result.append([start,end])
        return result