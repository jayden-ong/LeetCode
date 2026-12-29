class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        n, m = len(grid), len(grid[0])
        def is_valid(curr_row, curr_col):
            return 0 <= curr_row < n and 0 <= curr_col < m
        
        visited = set()
        answer = 0
        for i in range(n):
            for j in range(m):
                curr = 0
                if grid[i][j] == 0 or (i, j) in visited:
                    continue
                
                queue = deque()
                queue.append((i, j))
                visited.add((i, j))
                while queue:
                    curr_row, curr_col = queue.popleft()
                    curr += grid[curr_row][curr_col]
                    for direction in directions:
                        new_row, new_col = curr_row + direction[0], curr_col + direction[1]
                        if is_valid(new_row, new_col) and grid[new_row][new_col] > 0 and (new_row, new_col) not in visited:
                            queue.append((new_row, new_col))
                            visited.add((new_row, new_col))
                if curr % k == 0:
                    answer += 1
        return answer