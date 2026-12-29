class Solution:
    def minMoves(self, nums: List[int]) -> int:
        answer = 0
        for num in nums:
            answer += max(nums) - num
        return answer