class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0]) # number of row and col in the grid
        visited = set() # can have visited OR can change from "1" to "0" for visited grid  
        islands = 0

        def dfs(r, c):
            if (r < 0 or r >= rows or c < 0 or c >= cols     # nr, nc out of grid
                or grid[r][c] == "0"           # val in the grid is "0"
                or (r, c) in visited):         # already in visited
                return

            visited.add((r,c))

            for dr, dc in [[0, 1], [0,-1], [1, 0], [-1, 0]]:
                nr, nc = r + dr, c + dc
                dfs(nr, nc)

        # main loop: go through every grid -> only do bfs for "1" grid that's not already visited
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    dfs(r, c) # span visited to all island grid attached to this grid
                    islands += 1

        return islands