class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:
        answer = [0] * len(nums)
        largest_b = [nums[0]]
        curr = nums[0]
        for i in range(1, len(nums)):
            largest_b.append(max(largest_b[i - 1], nums[i]))

        smallest_a = [nums[-1]]
        curr = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            smallest_a.append(min(smallest_a[len(smallest_a) - 1], nums[i]))

        answer[-1] = largest_b[-1]

        smallest_a = smallest_a[::-1]
        for i in range(len(nums) - 2, -1, -1):
            if largest_b[i] <= smallest_a[i + 1]:
                answer[i] = largest_b[i]
            else:
                answer[i] = answer[i + 1]

        return answer
            
        