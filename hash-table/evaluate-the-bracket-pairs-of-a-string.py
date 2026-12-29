class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        open_bracket_index = []
        knowledge_dict = {}
        for key, val in knowledge:
            knowledge_dict[key] = val
        answer = ""
        for i, char in enumerate(s):
            if char == "(":
                open_bracket_index.append(i)
            elif char == ")":
                if s[open_bracket_index[-1] + 1:i] in knowledge_dict:
                    answer += knowledge_dict[s[open_bracket_index[-1] + 1:i]]
                else:
                    answer += "?"
                open_bracket_index.pop()
            else:
                if len(open_bracket_index) == 0:
                    answer += char
        return answer