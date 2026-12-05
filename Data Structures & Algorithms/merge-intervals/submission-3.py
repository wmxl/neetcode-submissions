class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        last_start = intervals[0][0]
        last_end = intervals[0][1]
        ans = []
        for i in intervals:
            start = i[0]
            end = i[1]
            if start <= last_end:
                last_end = max(end, last_end)
            else:
                ans.append([last_start, last_end])
                last_start, last_end = start, end
        ans.append([last_start, last_end])
        return ans

        