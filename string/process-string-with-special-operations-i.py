class Solution:
    def processStr(self, s: str) -> str:
        answer = ""
        for char in s:
            if char == "*":
                answer = answer[:len(answer) - 1]
            elif char == "#":
                answer += answer
            elif char == "%":
                answer = answer[::-1]
            else:
                answer += char
        return answer
            