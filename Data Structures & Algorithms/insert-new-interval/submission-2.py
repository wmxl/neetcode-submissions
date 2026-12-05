class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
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

    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        new_start = newInterval[0]
        new_end = newInterval[1]
        pos = 0
        for i in intervals:
            if new_start <= i[0]:
                break
            pos += 1
                
        intervals.insert(pos, newInterval)
        return self.merge(intervals)

        