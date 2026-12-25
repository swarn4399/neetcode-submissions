class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # arr = defaultdict(int)
        num_set = set()

        for i in range(len(nums)):
            # if nums[i] in arr.keys():
            #     return True
            # arr[nums[i]]+=1
            if nums[i] in num_set:
                return True
            num_set.add(nums[i])
        
        return False