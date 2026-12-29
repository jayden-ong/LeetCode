class Solution:
    def longestValidParentheses(self, s: str) -> int:
        left = 0
        right = 0
        answer = 0
        for char in s:
            if char == "(":
                left += 1
            else:
                right += 1
            
            if right > left:
                left = right = 0
            elif right == left:
                answer = max(answer, left * 2)
        left = right = 0
        for char in s[::-1]:
            if char == "(":
                left += 1
            else:
                right += 1
            
            if right < left:
                left = right = 0
            elif right == left:
                answer = max(answer, left * 2)
        return answer