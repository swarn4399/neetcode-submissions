class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []

        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            fix = i
            left = fix+1
            right = len(nums)-1
            while left<right:
                temp_sum = nums[fix]+nums[left]+nums[right]
                if temp_sum == 0:
                    res.append([nums[fix], nums[left], nums[right]])
                    while left<right and nums[left+1]==nums[left]:
                        left+=1
                    left+=1
                elif temp_sum < 0:
                    left+=1
                else:
                    right-=1

        return res