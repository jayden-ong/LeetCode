class Solution:
    def isGood(self, nums: List[int]) -> bool:
        nums.sort()
        if len(nums) != nums[-1] + 1:
            return False
        for i in range(len(nums)):
            if nums[i] != i + 1:
                if nums[i] == len(nums) - 1 and i == len(nums) - 1:
                    continue
                return False
        
        return True
                
        