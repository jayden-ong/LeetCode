class Solution:
    def minLights(self, lights: list[int]) -> int:
        lit_up = [0] * len(lights)
        for i, light in enumerate(lights):
            if light > 0:
                lit_up[max(0, i - light)] += 1
                if i + light + 1 < len(lights):
                    lit_up[i + light + 1] += -1
        
        newly_installed = -1
        light_status = answer = 0
        for i in range(len(lit_up)):
            light_status = max(0, light_status + lit_up[i])

            if light_status == 0 and i > newly_installed:
                answer += 1
                newly_installed = i + 2
        
        return answer