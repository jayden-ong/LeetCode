class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        answer = []
        for bulb in bulbs:
            if answer and answer[-1] == bulb:
                answer.pop()
            else:
                answer.append(bulb)
        return answer