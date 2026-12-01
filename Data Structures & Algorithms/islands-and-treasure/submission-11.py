class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])
        dis = [(1, 0),(-1, 0), (0, 1), (0, -1)]
        start = []

        def bfs(start):
            dist = 1
            q = deque(start)
            while q:
                for _ in range(len(q)):
                    xx, yy = q.popleft()
                    for di in dis:
                        x, y = xx + di[0], yy + di[1]
                        if not (0 <= x < m and 0 <= y < n ): continue
                        if dist >= grid[x][y]: continue
                        q.append((x, y))
                        grid[x][y] = dist
                dist += 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    start.append((i, j))
        # print(start)
        bfs(start)
        
        
