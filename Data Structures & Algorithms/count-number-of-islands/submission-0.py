class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0]) # number of row and col in the grid
        visited = set() # can have visited OR can change from "1" to "0" for visited grid  
        islands = 0

        def bfs(r, c):
            q = deque([(r,c)])
            visited.add((r,c))

            while q:
                r, c = q.popleft()
                for dr, dc in [[0, 1], [0,-1], [1, 0], [-1, 0]]:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols     # nr, nc are within grid
                        and grid[nr][nc] == "1"               # val in the grid is "1"
                        and (nr, nc) not in visited):         # not in visited
                        q.append((nr, nc))
                        visited.add((nr, nc))

        # main loop: go through every grid -> only do bfs for "1" grid that's not already visited
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r, c) # span visited to all island grid attached to this grid
                    islands += 1

        return islands