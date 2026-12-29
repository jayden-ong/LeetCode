class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        cost_to_reach_each_step = [0] * (n + 1)
        for i in range(1, n + 1):
            first_option = second_option = third_option = float('inf')
            if i - 1 >= 0:
                first_option = 1 + cost_to_reach_each_step[i - 1]
            if i - 2 >= 0:
                second_option = 4 + cost_to_reach_each_step[i - 2]
            if i - 3 >= 0:
                third_option = 9 + cost_to_reach_each_step[i - 3]
            cost_to_reach_each_step[i] = costs[i - 1] + min([first_option, second_option, third_option])
        return cost_to_reach_each_step[n]