class Solution:
    def minMoves(self, nums: List[int], limit: int) -> int:
        diffs = [0] * (2 + 2 * limit)
        for i in range(len(nums) // 2):
            a = min(nums[i], nums[len(nums) - i - 1])
            b = max(nums[i], nums[len(nums) - i - 1])

            diffs[2] += 2
            diffs[a + 1] -= 1
            diffs[a + b] -= 1
            diffs[a + b + 1] += 1
            diffs[b + limit + 1] += 1

        answer = float('inf')
        curr = 0
        for i in range(2, 2 * limit + 2):
            curr += diffs[i]
            answer = min(answer, curr)
           
        return answer