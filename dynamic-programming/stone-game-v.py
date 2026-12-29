class Solution:
    def stoneGameV(self, stoneValue: List[int]) -> int:
        '''
        memo_dict = {}
        def solve(left, right):
            if (left, right) in memo_dict:
                return memo_dict[(left, right)]
            
            if left == right:
                return 0
            
            answer = 0
            curr_sum = 0
            remaining_sum = sum(stoneValue[left:right + 1])
            for i in range(left, right):
                curr_sum += stoneValue[i]
                remaining_sum -= stoneValue[i]
                if curr_sum < remaining_sum:
                    answer = max(answer, curr_sum + solve(left, i))
                elif curr_sum > remaining_sum:
                    answer = max(answer, remaining_sum + solve(i + 1, right))
                else:
                    answer = max(answer, curr_sum + max(solve(left, i), solve(i + 1, right)))
            
            memo_dict[(left, right)] = answer
            return answer
        
        return solve(0, len(stoneValue) - 1)
        '''
        n = len(stoneValue)
        f = [[0] * n for _ in range(n)]
        maxl = [[0] * n for _ in range(n)]
        maxr = [[0] * n for _ in range(n)]

        for left in range(n - 1, -1, -1):
            maxl[left][left] = maxr[left][left] = stoneValue[left]
            total = stoneValue[left]
            suml = 0
            i = left - 1
            for right in range(left + 1, n):
                total += stoneValue[right]
                while i + 1 < right and (suml + stoneValue[i + 1]) * 2 <= total:
                    suml += stoneValue[i + 1]
                    i += 1
                if left <= i:
                    f[left][right] = max(f[left][right], maxl[left][i])
                if i + 1 < right:
                    f[left][right] = max(f[left][right], maxr[i + 2][right])
                if suml * 2 == total:
                    f[left][right] = max(f[left][right], maxr[i + 1][right])
                maxl[left][right] = max(
                    maxl[left][right - 1], total + f[left][right]
                )
                maxr[left][right] = max(
                    maxr[left + 1][right], total + f[left][right]
                )

        return f[0][n - 1]