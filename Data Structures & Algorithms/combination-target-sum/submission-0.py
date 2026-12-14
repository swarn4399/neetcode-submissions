class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, curr = [],[]

        def find(start, target):
            if target == 0:
                res.append(curr[:])
                return
            for i in range(start, len(nums)):
                if nums[i]<=target:
                    curr.append(nums[i])
                    find(i,target-nums[i])
                    curr.pop()
        
        find(0, target)
        return res
        