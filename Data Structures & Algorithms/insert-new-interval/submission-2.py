class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals = sorted(intervals + [newInterval])

        stack = []
        for i in intervals:
            if stack and stack[-1][1]>=i[0]:
                temp = stack[-1]
                stack.pop()
                stack.append([temp[0], max(temp[1],i[1])])
            else:
                stack.append(i)
        return stack
