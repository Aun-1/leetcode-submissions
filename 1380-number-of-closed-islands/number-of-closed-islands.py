class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        # def DFS(r,c):
        #     if r < 0 or r >= m or c < 0 or c >= n:
        #         return 
        #     if grid[r][c] == 1 or grid[r][c] == -1:
        #         return 
        #     grid[r][c]=-1
        #     DFS(r+1,c)
        #     DFS(r-1,c)
        #     DFS(r,c+1)
        #     DFS(r,c-1)
        def BFS(r, c):
            if grid[r][c] != 0:                  # only start on unvisited land
                return
            grid[r][c] = -1                      # mark the start
            queue = deque([(r, c)])
            while queue:
                row, col = queue.popleft()
                for nr, nc in [(row+1, col), (row-1, col), (row, col+1), (row, col-1)]:
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = -1        # mark when adding
                        queue.append((nr, nc))

        for i in range(m):
            BFS(i,0)
            BFS(i,n-1)
        for j in range(n):
            BFS(0,j)
            BFS(m-1,j)
        
        island = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:
                    island+=1
                    BFS(i,j)
        
        return island
