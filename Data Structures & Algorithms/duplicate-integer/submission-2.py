class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arr = defaultdict(int)

        for i in range(len(nums)):
            if nums[i] in arr.keys():
                return True
            arr[nums[i]]+=1
        
        return False