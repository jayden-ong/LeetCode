class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        def is_valid(curr_row, curr_col):
            return 0 <= curr_row < n and 0 <= curr_col < m
        
        answer = 0
        visited = set()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 or (i, j) in visited:
                    continue
                invalid = False
                cells_to_search = deque()
                cells_to_search.append((i, j))
                visited.add((i, j))
                while cells_to_search:
                    curr_row, curr_col = cells_to_search.popleft()
                    if curr_row == 0 or curr_row == n - 1 or curr_col == 0 or curr_col == m - 1:
                        invalid = True
                    
                    for direction in directions:
                        new_row, new_col = curr_row + direction[0], curr_col + direction[1]
                        if is_valid(new_row, new_col) and (new_row, new_col) not in visited and grid[new_row][new_col] == 0:
                            cells_to_search.append((new_row, new_col))
                            visited.add((new_row, new_col))

                if not invalid:
                    answer += 1
        return answer