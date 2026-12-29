class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if sum / num > 9:
            return ""
        
        answer = ""
        sum_left = sum
        for i in range(num):
            num_added = min(9, sum_left)
            answer += str(num_added)
            sum_left -= num_added 
        return answer