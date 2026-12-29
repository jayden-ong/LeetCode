class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        digit_sums = []
        nums_index = {}
        for (i, num) in enumerate(nums):
            curr = 0
            for digit in str(num):
                curr += int(digit)
            digit_sums.append((curr, num))
            nums_index[num] = i
        
        digit_sums.sort()
        answer = 0
        for i, (digit_sum, num) in enumerate(digit_sums):
            if num != nums[i]:
                nums[i], nums[nums_index[num]] = nums[nums_index[num]], nums[i]
                nums_index[nums[nums_index[num]]], nums_index[num] = nums_index[num], i
                answer += 1
        return answer
