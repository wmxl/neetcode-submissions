class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x:x[1])
        last_end = -9999999
        ans = 0
        for i in intervals:
            start = i[0]
            end = i[1]
            if start < last_end:
                ans += 1
                continue
            last_end = end
        return ans