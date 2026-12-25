class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setnum = set(nums)
        max_count = 0

        for num in setnum:
            if num-1 in setnum:
                continue
            count = 1
            temp = num
            while temp+1 in setnum:
                count+=1
                temp+=1
            max_count = max(max_count, count)

        return max_count