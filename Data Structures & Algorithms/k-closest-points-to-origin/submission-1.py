class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []

        dist = []
        for p in points:
            distance = (p[0]**2)+(p[1]**2)
            heapq.heappush(dist, (distance,p))

        for i in range(k):
            temp = heapq.heappop(dist)
            res.append(temp[1])

        return res