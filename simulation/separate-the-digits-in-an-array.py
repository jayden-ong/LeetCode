class Solution:
    def separateDigits(self, nums: List[int]) -> List[int]:
        answer = []
        for num in nums:
            for char in str(num):
                answer.append(int(char))
        return answer
        