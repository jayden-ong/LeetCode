class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        prefix_sum = [0]
        curr = 0
        for num in nums:
            prefix_sum.append(prefix_sum[-1] + num)
        
        answer = float('inf')
        for length in range(l, r + 1):
            for i in range(len(nums) - length + 1):
                curr_answer = prefix_sum[i + length] - prefix_sum[i]
                if 0 < curr_answer < answer:
                    answer = curr_answer
        if answer == float('inf'):
            return -1
        return answer