class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        m = len(board)
        n = len(board[0])


        visited = []
        for _ in range(m):
            visited.append([False]*n)
        
        ships = 0

        def BFS(row, column):
            board[row][column] = '.'                 # sink the start cell
            queue = deque([(row, column)])
            while queue:
                r, c = queue.popleft()
                for nr, nc in [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]:
                    if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'X':
                        board[nr][nc] = '.'          # sink when adding
                        queue.append((nr, nc))

        # def DFS(row, column):
        #     if row<0 or row>=m or column < 0 or column >= n:
        #         return 
        #     if board[row][column] != 'X' or visited[row][column]==True:
        #         return 
        #     board[row][column] = True
        #     DFS(row + 1, column)
        #     DFS(row -1, column)
        #     DFS(row, column + 1)
        #     DFS(row, column - 1)

        
        for row in range(m):
            for column in range(n):
                if board[row][column] == "X" and not visited[row][column]:
                    ships += 1
                    BFS(row, column)
        
        return ships
                
        
        
