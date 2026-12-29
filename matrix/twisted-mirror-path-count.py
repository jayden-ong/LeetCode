class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        MOD = pow(10, 9) + 7
        directions = [(1, 0), (0, 1)]
        inverse_directions = [(-1, 0), (0, -1)]
        n, m = len(grid), len(grid[0])
        def is_valid(curr_row, curr_col):
            return 0 <= curr_row < n and 0 <= curr_col < m

        queue = deque()
        queue.append((0, 0))
        dp = [[{'right': 0, 'down': 0} for _ in range(m)] for _ in range(n)]
        dp[0][0]['right'] += 1
        visited = set()
        visited.add((0, 0))
        while queue:
            curr_row, curr_col = queue.popleft()

            if is_valid(curr_row - 1, curr_col):
                if grid[curr_row - 1][curr_col] == 1:
                    dp[curr_row][curr_col]['down'] += dp[curr_row - 1][curr_col]['right'] 
                else:
                    dp[curr_row][curr_col]['down'] += dp[curr_row - 1][curr_col]['right'] + dp[curr_row - 1][curr_col]['down']
            
            if is_valid(curr_row, curr_col - 1):
                if grid[curr_row][curr_col - 1] == 1:
                    dp[curr_row][curr_col]['right'] += dp[curr_row][curr_col - 1]['down'] 
                else:
                    dp[curr_row][curr_col]['right'] += dp[curr_row][curr_col - 1]['right'] + dp[curr_row][curr_col - 1]['down']
            
            for direction in directions:
                new_row, new_col = curr_row + direction[0], curr_col + direction[1]
                if is_valid(new_row, new_col) and (new_row, new_col) not in visited:
                    visited.add((new_row, new_col))
                    queue.append((new_row, new_col))
        return (dp[-1][-1]['right'] + dp[-1][-1]['down']) % MOD