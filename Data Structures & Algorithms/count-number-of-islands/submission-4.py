class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # count = 0
        # directions
        # visited = set()

        # def bfs(r,c):
            # setup q as deque and append (r,c)
            # while q:
            # for dr, dc in directions: if in the grid and not visited and 1 -> add into visited, append to q 

        # for r and c: check if 1 and not visited -> add count, add visited, bfs(r,c)
        # return count

        count = 0
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r,c):
            q = deque([(r,c)])
            while q:
                r,c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr,nc) not in visited and grid[nr][nc] == "1":
                        visited.add((nr,nc))
                        q.append((nr,nc))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    count += 1
                    visited.add((r,c))
                    bfs(r,c)

        return count

