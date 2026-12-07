class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r,c):
            if not (0 <= r < ROWS) or not (0 <= c < COLS) or (r,c) in visited or grid[r][c] == "0":
                return 
            
            visited.add((r,c))
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                dfs(nr,nc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    count += 1
                    dfs(r,c)

        return count

