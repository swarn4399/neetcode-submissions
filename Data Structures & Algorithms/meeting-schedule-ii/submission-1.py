"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted(i.start for i in intervals)
        end = sorted(i.end for i in intervals)

        s1,e1, count = 0,0,0

        while s1<len(start):
            if start[s1]<end[e1]:
                count+=1
            else:
                e1+=1
            s1+=1
        
        return count