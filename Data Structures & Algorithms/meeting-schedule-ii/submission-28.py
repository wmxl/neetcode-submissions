"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x:x.start)
        endtime = []
        ans = 0
        for i in intervals:
            heapq.heappush(endtime, i.end)
            while i.start >= endtime[0]:
                heapq.heappop(endtime)
            # print(endtime)
            if i.start < endtime[0]:             
                ans = max(ans, len(endtime))
                # print(endtime)
        return ans