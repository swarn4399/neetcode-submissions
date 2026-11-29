class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxvol = 0
        left, right = 0, len(heights)-1

        while left<right:
            currvol = min(heights[left], heights[right])*(right-left)
            maxvol = max(maxvol, currvol)
            if heights[left]<=heights[right]:
                left+=1
            else:
                right-=1

        return maxvol