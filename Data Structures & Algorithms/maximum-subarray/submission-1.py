class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        sum_so_far = nums[0]
        for i in range(1,len(nums)):
            sum_so_far = max(sum_so_far+nums[i], nums[i])
            max_sum = max(max_sum, sum_so_far)

        return max_sum