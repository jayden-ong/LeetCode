class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        answer = -1
        left = 0
        curr_sum = 0
        for right in range(len(nums)):
            curr_sum += nums[right]
            while left <= right and curr_sum > target:
                curr_sum -= nums[left]
                left += 1
            
            if curr_sum == target:
                answer = max(answer, right - left + 1)
        if answer == -1:
            return -1
        return len(nums) - answer